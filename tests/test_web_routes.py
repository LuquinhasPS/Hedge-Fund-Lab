
import http.client
import json
import sys
import threading
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts"), str(ROOT / "dashboard")]
import server  # noqa: E402


@pytest.fixture
def web():
    with server.ReusableTCPServer(("127.0.0.1", 0), server.Handler) as httpd:
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        yield httpd.server_address[1]
        httpd.shutdown()
        thread.join()


def request(port, path, method="GET", **headers):
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=20)
    connection.request(method, path, b"{}" if method == "POST" else None, headers)
    response = connection.getresponse()
    result = response.status, response.read().decode(), dict(response.getheaders())
    connection.close()
    return result


def test_session_token_supports_new_clients(web):
    status, body, _ = request(web, "/api/platform/session")
    assert status == 200
    assert json.loads(body) == {"csrf_token": server.platform_api.CSRF_TOKEN}
    assert request(web, "/api/platform/session?unexpected=1")[0] == 400


def test_h2_posts_closed_but_active_dispatch_preserved(web):
    headers = {
        "Origin": f"http://127.0.0.1:{web}",
        "X-CSRF-Token": server.platform_api.CSRF_TOKEN,
    }
    assert request(web, "/api/h2/run", "POST", **headers)[0] == 404
    for route, handler in (
        ("/api/radar/prepare", "_handle_radar"),
        ("/api/platform/global-replay", "_handle_platform"),
    ):

        def dispatch(self, body):
            assert body == b"{}"
            return self._send_json({"active_dispatch": True})

        with patch.object(server.Handler, handler, dispatch):
            status, body, _ = request(web, route, "POST", **headers)
            assert status == 200 and json.loads(body)["active_dispatch"]


@pytest.mark.parametrize("route", [
    "/legacy", "/legacy/paper", "/legacy/h2", "/legacy/backtests", "/paper",
    "/h2", "/index.html", "/style.css", "/data.json", "/api/forward/status", "/api/h2/status",
])
def test_removed_routes(web, route):
    for method in ("GET", "HEAD", "POST"):
        headers = {"Origin": f"http://127.0.0.1:{web}", "X-CSRF-Token": server.platform_api.CSRF_TOKEN}
        assert request(web, route, method, **headers)[0] == 404


def test_navigation(web):
    body = request(web, "/")[1]
    assert "/legacy" not in body
    primary = body.split('aria-label="Navegação principal">')[1].split("</nav>")[0]
    assert all(
        label in primary
        for label in (
            "Carteira",
            "Operações",
            "Agentes",
            "Comparação",
            "Replay abril–novembro",
        )
    )
    assert all(
        label not in primary
        for label in ("Dados", "Legacy", "Pesquisa", "Operação diária PETR4")
    )
    assert 'class="hfl-archive"' in body


@pytest.mark.parametrize(
    "route,area",
    [
        ("/operations", "operacoes"),
        ("/comparison", "comparacao"),
        ("/wallets/new", "inicio"),
        ("/dividends", "inicio"),
        ("/data", "auditoria"),
        ("/laboratory", "carteira"),
    ],
)
def test_redesigned_routes_get_head_and_shared_assets(web, route, area):
    status, body, headers = request(web, route)
    assert status == 200 and f'data-default-area="{area}"' in body
    assert "/product.css?v=9" in body and "/product.js?v=6" in body
    head, empty, head_headers = request(web, route, "HEAD")
    assert head == 200 and not empty
    assert headers["Content-Length"] == head_headers["Content-Length"]
    assert request(web, "/product.css")[0] == request(web, "/product.js")[0] == 200


def test_active_overview_never_reads_independent_h2(web):
    status, body, _ = request(web, "/api/platform/overview")
    assert status == 200
    data = json.loads(body)
    assert data["read_only"] and data["execution_multiasset_available"] is False
    assert (
        not {"wallets", "decision", "supervision", "attention", "scientific"}
        & data.keys()
    )
    assert all(j["module"] != "H2" for j in data["jobs"].get("data", []))
    assert request(web, "/api/platform/jobs")[0] == 200


def test_market_base_endpoints_need_csrf_and_an_empty_body(web, monkeypatch, tmp_path):
    import market_base_api

    monkeypatch.setattr(market_base_api, "ROOT", tmp_path)
    started = []
    monkeypatch.setattr(
        market_base_api, "start", lambda: started.append(1) or market_base_api.status()
    )
    status, body, _ = request(web, "/api/platform/market-base", Host=f"127.0.0.1:{web}")
    token = json.loads(body)["csrf_token"]
    assert status == 200 and json.loads(body)["running"] is False

    def post(payload, csrf):
        headers = {"Host": f"127.0.0.1:{web}", "Origin": f"http://127.0.0.1:{web}"}
        headers |= {"Content-Type": "application/json", "X-CSRF-Token": csrf}
        connection = http.client.HTTPConnection("127.0.0.1", web, timeout=20)
        connection.request("POST", "/api/platform/market-base/update", payload, headers)
        return connection.getresponse().status

    assert post(b"{}", "wrong") == 403
    assert post(b'{"x":1}', token) == 400
    assert post(b"{}", token) == 202 and started == [1]


def test_tailnet_host_only_when_named_and_only_with_https_origin(web, monkeypatch):
    tailnet = "hedge-fund-lab.example.ts.net"
    monkeypatch.delenv("HFL_PUBLIC_HOST", raising=False)
    assert request(web, "/", Host=tailnet, Origin=f"https://{tailnet}")[0] == 403
    monkeypatch.setenv("HFL_PUBLIC_HOST", tailnet)
    assert request(web, "/", Host=tailnet, Origin=f"https://{tailnet}")[0] == 200
    assert request(web, "/", Host=tailnet)[0] == 200  # navigation without Origin
    assert request(web, "/", Host=tailnet, Origin=f"http://{tailnet}")[0] == 403
    other = "other.example.ts.net"
    assert request(web, "/", Host=other, Origin=f"https://{other}")[0] == 403
    local = f"127.0.0.1:{web}"
    assert request(web, "/", Host=local, Origin=f"http://{local}")[0] == 200
    assert request(web, "/", Host=local, Origin=f"https://{local}")[0] == 403


def test_radar_index_never_opens_an_inventory(web, monkeypatch):
    api = server.platform_api
    entry = dict(id="demo", session="2026-10-13", mode="SYNTHETIC_DEMO",
                 universe=["PETR4"], private="not public")
    monkeypatch.setattr(api.runs, "load", lambda: {"selected": "demo", "runs": {"demo": entry}})
    monkeypatch.setattr(api, "runner", lambda: entry)
    monkeypatch.setattr(api.runs, "inventory", lambda *_: pytest.fail("full scan"))
    status, body, _ = request(web, "/api/platform/radar-index")
    assert status == 200
    index = json.loads(body)
    assert index["read_only"] and index["runner"] == index["selected"] == "demo"
    assert index["runs"][0]["selected"] and "private" not in body
    assert request(web, "/api/platform/radar-index?run=demo")[0] == 400


def test_batch_requests_validate_parameters(web):
    for suffix in ("?wallet=", "?wallet=a&wallet=b", "?unknown=1"):
        assert request(web, "/api/portfolio/histories" + suffix)[0] == 400
