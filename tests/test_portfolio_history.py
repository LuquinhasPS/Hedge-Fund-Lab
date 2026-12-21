"""RAW reference marks and economic-date portfolio history, with no writes/network."""

import copy
import sys
from pathlib import Path

import pandas as pd
import pytest

PROJECT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(PROJECT / "dashboard"), str(PROJECT / "scripts"), str(PROJECT)]
import portfolio_history_api as h  # noqa: E402
from test_market_base import daily  # noqa: E402


@pytest.fixture(autouse=True)
def empty_market_base(tmp_path, monkeypatch):
    monkeypatch.setattr(h.base, "ROOT", tmp_path / "market-base")  # real data never leaks
    h.base._verified.cache_clear()


@pytest.fixture
def portfolio(tmp_path, monkeypatch):
    m = h.manual
    monkeypatch.setattr(m, "ROOT", tmp_path / "personal")
    wallet = m.post(
        "confirm",
        {
            "request": {
                "kind": "CREATE",
                "name": "Carteira",
                "nature": "SIMULATION",
                "capital": "1000.00",
                "start_date": "2026-10-13",
            },
            "command_id": "wallet",
            "preview_token": None,
            "confirm": True,
        },
    )["wallet"]
    operations = [
        ("2026-10-13", "PETR4", "BUY", "20", "10.00", "1.00"),
        ("2026-10-14", "PETR4", "SELL", "5", "12.00", "2.00"),
        ("2026-10-14", "VALE3", "BUY", "10", "21.00", "1.00"),
        ("2026-10-15", "PETR4", "BUY", "10", "11.00", "3.00"),
    ]
    for i, (day, ticker, side, quantity, price, costs) in enumerate(operations):
        request = {
            "kind": "TRADE",
            "wallet": wallet["id"],
            "trade": {
                "economic_date": day,
                "ticker": ticker,
                "side": side,
                "quantity": quantity,
                "price": price,
                "costs": costs,
            },
        }
        preview = m.post("preview", {"request": request})
        wallet = m.post(
            "confirm",
            {
                "request": request,
                "command_id": "trade-" + str(i),
                "preview_token": preview["preview_token"],
                "confirm": True,
            },
        )["wallet"]
    return wallet


def book():
    return {
        "2026-10-13": {
            "PETR4": {"price": "10.00", "sources": []},
            "VALE3": {"price": "20.00", "sources": []},
        },
        "2026-10-14": {
            "PETR4": {"price": "11.00", "sources": []},
            "VALE3": {"price": "21.00", "sources": []},
        },
    }


def projection(wallet, quotes=None):
    return h.build(
        wallet,
        book() if quotes is None else quotes,
        [],
        today="2026-10-15",
        last_closed="2026-10-14",
        calendar=h.observed.calendar(),
    )


def test_historical_quantities_cash_costs_and_current_estimate_are_separate(portfolio):
    before = h.manual.path().read_bytes()
    d = projection(portfolio)
    daily = d["daily_history"]
    assert [p["session"] for p in daily] == ["2026-10-13", "2026-10-14", "2026-10-15"]
    assert [p["equity"] for p in daily] == ["999.00", "1021.00", None]
    assert daily[-1]["state"] == "PENDING_CLOSE"
    assert d["valuation"]["equity"] == "1018.00"
    assert d["valuation"]["positions_through"] == "2026-10-15"
    assert d["valuation"]["price_session"] == "2026-10-14"
    assert h.manual.path().read_bytes() == before


def test_periods_and_session_trades(portfolio):
    d = projection(portfolio)
    p = {x["key"]: x for x in d["periods"]}
    assert [x["key"] for x in d["periods"]][-1] == "inception"
    assert (p["1d"]["state"], p["1d"]["anchor_session"], p["1d"]["change"]) == (
        "AVAILABLE",
        "2026-10-13",
        "22.00",
    )
    assert (
        p["inception"]["change"] == "21.00"
        and p["inception"]["end_session"] == "2026-10-14"
    )
    assert p["inception"]["anchor_equity"] == "1000.00"
    for k in ("5d", "ytd", "12m"):
        assert p[k]["state"] == "INSUFFICIENT_HISTORY" and p[k]["change"] is None
    day = d["daily_history"][1]["trades"]
    assert [(t["ticker"], t["side"], t["origin"]) for t in day] == [
        ("PETR4", "SELL", "MANUAL"),
        ("VALE3", "BUY", "MANUAL"),
    ]


def test_correction_changes_the_economic_day_and_keeps_original_history(portfolio):
    trade = portfolio["trades"][2]
    request = {
        "kind": "CORRECTION",
        "wallet": portfolio["id"],
        "target": trade["id"],
        "reason": "Custo corrigido",
        "trade": {
            **{
                k: trade[k]
                for k in ("economic_date", "ticker", "side", "quantity", "price")
            },
            "costs": "0.50",
        },
    }
    preview = h.manual.post("preview", {"request": request})
    corrected = h.manual.post(
        "confirm",
        {
            "request": request,
            "command_id": "correction",
            "preview_token": preview["preview_token"],
            "confirm": True,
        },
    )["wallet"]
    d = projection(corrected)
    assert d["daily_history"][0]["equity"] == "999.00"
    assert d["daily_history"][1]["equity"] == "1021.50"
    assert d["valuation"]["equity"] == "1018.50"
    assert corrected["audit"][2]["trade"]["costs"] == "1.00"


def test_missing_quote_is_not_cost_basis_or_a_carried_forward_close(portfolio):
    quotes = book()
    del quotes["2026-10-14"]["VALE3"]
    d = projection(portfolio, quotes)
    assert d["valuation"]["equity"] is None
    assert d["valuation"]["missing"] == ["VALE3"]
    assert d["daily_history"][1]["equity"] is None
    assert d["daily_history"][1]["state"] == "MISSING_QUOTES"
    assert d["price_history"][1]["prices"]["VALE3"] is None


def test_no_prices_all_cash_zero_capital_and_no_history_before_start(portfolio):
    no_prices = projection(portfolio, {})
    assert no_prices["valuation"]["equity"] is None
    cash_wallet = copy.deepcopy(portfolio)
    cash_wallet.update(
        trades=[], positions=[], cash="0.00", capital="0.00", start_date="2026-10-14"
    )
    d = projection(cash_wallet, {})
    assert (
        d["valuation"]["equity"] == "0.00" and d["valuation"]["return_fraction"] is None
    )
    assert all(p["session"] >= "2026-10-14" for p in d["daily_history"])


def test_get_is_read_only_and_strict_about_wallet_identity(portfolio, monkeypatch):
    before = h.manual.path().read_bytes()
    monkeypatch.setattr(h, "quote_book", lambda symbols, since=None: (book(), []))
    monkeypatch.setattr(h.radar, "now", lambda: pd.Timestamp("2026-10-15T12:00:00-03:00"))
    d = h.get({"wallet": portfolio["id"]})
    assert d["wallet_revision"] == portfolio["revision"] and d["read_only"]
    assert h.manual.path().read_bytes() == before
    with pytest.raises(ValueError):
        h.get({"wallet": "other-wallet"})
    with pytest.raises(ValueError):
        h.get({"wallet": portfolio["id"], "unexpected": "value"})


@pytest.fixture
def sources(tmp_path, monkeypatch):
    h.verified_input.cache_clear()
    manifest = h.radar.manifest("live")
    entries = {}
    for i in range(2):
        root = tmp_path / ("source-" + str(i))
        folder = h.radar.folder_for(root, "PETR4", "2026-10-14")
        folder.mkdir(parents=True)
        (folder / "input.json").write_text("input " + str(i))
        (folder / "bars.csv").write_text("bars")
        entries[str(i)] = {
            "id": "run-" + str(i),
            "root": root,
            "mode": "CONSULTATIVE_SANDBOX",
            "universe": ["PETR4"],
            "session": "2026-10-14",
        }
    entries["synthetic"] = {**entries["0"], "id": "synthetic", "mode": "SYNTHETIC_DEMO"}
    monkeypatch.setattr(h.runs, "load", lambda: {"runs": entries})
    monkeypatch.setattr(h.runs, "root_of", lambda entry: entry["root"])
    monkeypatch.setattr(h.radar, "now", lambda: pd.Timestamp("2026-10-15T12:00:00-03:00"))
    data = {
        "manifest": manifest,
        "manifest_sha256": h.radar.digest(manifest),
        "prepared_at": "2026-10-15T10:00:00-03:00",
        "adjusted_close": 999.0,
        "raw_bar": {
            "abertura": 10.0,
            "maxima": 12.0,
            "minima": 9.0,
            "fechamento": 11.0,
            "volume": 1000.0,
        },
    }
    monkeypatch.setattr(h.radar, "checked_input", lambda *args: copy.deepcopy(data))
    return entries, data


def test_sources_use_raw_not_adjusted_and_exclude_synthetic(sources):
    quotes, issues = h.quote_book(["PETR4"])
    assert quotes["2026-10-14"]["PETR4"]["price"] == "11.0"
    assert len(quotes["2026-10-14"]["PETR4"]["sources"]) == 2
    assert not issues


def test_conflicting_raw_references_become_gap(sources, monkeypatch):
    _, data = sources

    def source(root, *args):
        value = copy.deepcopy(data)
        value["raw_bar"]["fechamento"] = 11.0 if root.name == "source-0" else 12.0
        return value

    monkeypatch.setattr(h.radar, "checked_input", source)
    quotes, issues = h.quote_book(["PETR4"])
    assert quotes["2026-10-14"]["PETR4"] is None
    assert issues[-1]["reason"] == "CONFLICTING_RAW_REFERENCES"


def test_corruption_or_future_availability_never_supplies_prices(sources):
    _, data = sources
    data["prepared_at"] = "2026-10-16T10:00:00-03:00"
    quotes, issues = h.quote_book(["PETR4"])
    assert not quotes and len(issues) == 2


def test_cached_input_is_rechecked_when_a_source_file_changes(sources, monkeypatch):
    entries, _ = sources
    h.quote_book(["PETR4"])
    folder = h.radar.folder_for(entries["0"]["root"], "PETR4", "2026-10-14")
    (folder / "bars.csv").write_text("corrupted bars")
    monkeypatch.setattr(
        h.radar,
        "checked_input",
        lambda *args: (_ for _ in ()).throw(ValueError("corrupted")),
    )
    quotes, issues = h.quote_book(["PETR4"])
    assert len(quotes["2026-10-14"]["PETR4"]["sources"]) == 1
    assert len(issues) == 1


def test_market_base_supplies_sessions_and_disagreement_is_a_gap(sources):
    entries, data = sources
    for day, close in (("2026-10-13", 9.5), ("2026-10-14", 11.0)):
        item = h.base.target("daily", pd.Timestamp(day).date())
        h.base.acquire(item, lambda url, day=day, close=close: daily(day, close))
    quotes, issues = h.quote_book(["PETR4"], "2026-10-13")
    assert quotes["2026-10-13"]["PETR4"]["price"] == "9.5"  # only in the base
    assert quotes["2026-10-13"]["PETR4"]["sources"][0]["source"] == "B3_MARKET_BASE"
    assert quotes["2026-10-14"]["PETR4"]["price"] == "11.0"  # equal Decimals merge
    assert len(quotes["2026-10-14"]["PETR4"]["sources"]) == 3 and not issues
    assert "2026-10-13" not in h.quote_book(["PETR4"], "2026-10-14")[0]  # floor
    h.verified_input.cache_clear()
    data["raw_bar"]["fechamento"] = 11.5  # radar now disagrees with the base
    quotes, issues = h.quote_book(["PETR4"], "2026-10-13")
    assert quotes["2026-10-14"]["PETR4"] is None
    assert issues[-1]["reason"] == "CONFLICTING_RAW_REFERENCES"


def test_dividends_are_equity_when_receivable_and_cash_only_when_paid(portfolio):
    from test_dividends import PN, raw, rec

    sample = raw(
        rec(
            PN, "JRS CAP PROPRIO", "1,00", "13/10/2026", "14/10/2026"
        ),  # 20 sh: net 17.00
        rec(
            PN, "DIVIDENDO", "0,50", "14/10/2026", "20/10/2026"
        ),  # 15 sh: 7.50 receivable
        rec(PN, "DIVIDENDO", "9,00", "30/10/2026", ""),  # announced: 25 sh x 9
    )
    assert h.dividends.refresh("PETR4", lambda u: sample) == "WRITTEN"
    d = projection(portfolio)
    assert {k: d["dividends"][k] for k in ("received", "receivable", "announced")} == {
        "received": "17.00",
        "receivable": "7.50",
        "announced": "225.00",
    }
    assert [e["state"] for e in d["dividends"]["events"]] == [
        "RECEBIDO",
        "A_RECEBER",
        "PREVISTO",
    ]
    v = d["valuation"]
    # DP-30 A: not booked yet -> still equity (never cash), and not "received" in the ledger
    assert (v["dividends_received"], v["dividends_receivable"]) == ("0.00", "7.50")
    assert v["equity"] == "1042.50"  # 1018.00 + 17.00 + 7.50; announced is not equity
    assert v["cash_available"] == v["cash"]
    day13, day14 = d["daily_history"][:2]
    assert (day13["dividends_received"], day13["dividends_receivable"]) == (
        "0.00",
        "17.00",
    )
    assert day13["equity"] == "1016.00"
    assert (day14["dividends_received"], day14["dividends_receivable"]) == (
        "0.00",
        "7.50",
    )
    assert day14["equity"] == "1045.50"


def test_booking_moves_received_into_ledger_cash_without_double_counting(portfolio):
    from test_dividends import PN, raw, rec

    sample = raw(
        rec(PN, "JRS CAP PROPRIO", "1,00", "13/10/2026", "14/10/2026"),  # 17.00 net
        rec(PN, "DIVIDENDO", "0,50", "14/10/2026", "20/10/2026"),  # receivable
    )
    h.dividends.refresh("PETR4", lambda u: sample)
    before = projection(portfolio)
    cash0 = h.b.dec(portfolio["cash"])
    out = h.dividends.book_received("2026-10-15")
    assert (out["booked"], out["already"], out["refused"]) == (1, 0, [])  # RECEBIDO only
    assert h.dividends.book_received("2026-10-15")["booked"] == 0  # idempotent
    wallet = h.manual.get({"wallet": portfolio["id"]})["selected"]
    assert wallet["revision"] != portfolio["revision"]  # open proposals become stale
    assert [d["net"] for d in wallet["dividends"]] == ["17.00"]
    assert h.b.dec(wallet["cash"]) == cash0 + 17
    assert wallet["dividends_received"] == "17.00"
    after = projection(wallet)
    v = after["valuation"]
    assert (v["dividends_received"], v["dividends_receivable"]) == ("17.00", "7.50")
    assert v["cash_available"] == v["cash"] == wallet["cash"]
    assert v["equity"] == before["valuation"]["equity"] == "1042.50"
    assert [p["equity"] for p in after["daily_history"]] == [
        p["equity"] for p in before["daily_history"]
    ]
    assert [p["dividends_received"] for p in after["daily_history"]] == [
        "0.00",
        "17.00",
        "17.00",
    ]  # from the payment date, via the ledger replay
    assert after["daily_history"][0]["cash"] == before["daily_history"][0]["cash"]


def test_batch_reuses_quotes_not_balances(portfolio, monkeypatch):
    a = dict(portfolio, comparison_group="group")
    b = dict(a, id="second", revision="other", capital="2000.00", cash="1900.00")
    other = dict(a, id="outside", comparison_group=None, start_date="2026-10-09")
    wallets = [a, b, other]
    calls = []

    def catalog(query):
        return {"wallets": wallets, "selected": next(
            (w for w in wallets if w["id"] == query.get("wallet")), None
        )}

    def quotes(symbols, since):
        calls.append((symbols, since))
        return book(), []

    monkeypatch.setattr(h.manual, "get", catalog)
    monkeypatch.setattr(h, "quote_book", quotes)
    monkeypatch.setattr(h.radar, "now", lambda: pd.Timestamp("2026-10-15T12:00:00-03:00"))
    group = h.histories({"wallet": a["id"]})["histories"]
    assert len(calls) == 1 and set(group) == {a["id"], b["id"]}
    assert group[a["id"]] == h.get({"wallet": a["id"]})
    assert group["second"]["periods"] == h.get({"wallet": "second"})["periods"]
    assert "references" not in group["second"]
    calls.clear()
    rows = h.histories({})["histories"]
    assert len(calls) == 2 and len(rows) == 3
    assert rows["second"]["wallet_revision"] == "other"
    assert rows["second"]["initial_capital"] != rows[a["id"]]["initial_capital"]
    for w in wallets:
        full = h.get({"wallet": w["id"]})
        assert rows[w["id"]]["daily_history"] == [
            {k: point[k] for k in ("session", "state", "equity")}
            for point in full["daily_history"]
        ]
    assert list(h.histories({"wallet": "outside"})["histories"]) == ["outside"]
    with pytest.raises(ValueError):
        h.histories({"wallet": ""})
    with pytest.raises(ValueError):
        h.histories({"invalid": "query"})


def test_parallel_requests_validate_each_input_once(sources, monkeypatch):
    import time
    from concurrent.futures import ThreadPoolExecutor

    _, data = sources
    calls = []

    def check(root, ticker, day):
        calls.append(root)
        time.sleep(0.03)
        return copy.deepcopy(data)

    monkeypatch.setattr(h.radar, "checked_input", check)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(h.quote_book, [["PETR4"]] * 4))
    assert len(calls) == 2
    assert all(r == results[0] and not r[1] for r in results)
