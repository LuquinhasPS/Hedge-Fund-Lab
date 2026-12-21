"""Read-only monitoring: real sealed evidence and isolated persisted ledger fixtures."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "dashboard"), str(ROOT / "scripts")]
import monitoring_api as api  # noqa: E402

V1 = "v7-5a78ea5d15214e37bcae18f167ffcee3"
V2 = "v74-76d07c0d32444cecaf07e875deacb519"


def test_primary_decisions_and_no_implied_execution():
    if not (api.platform.pm2.OUTPUT / V2 / "result.json").exists():
        pytest.skip("local sealed evidence absent")
    with api.platform.cli2.no_network():
        v1 = api.platform.public_global(V1)
        d = api.get({"wallet": "global:" + V2})
    assert v1["validation_status"] == "REJECTED_BY_VALIDATOR"
    assert d["decision"]["validation_status"] == "VALID_PROPOSAL"
    assert d["decision"]["result"]["response"]["target_cash_weight"] == "1.00"
    assert d["summary"]["cash"] == "100000.00"
    assert d["positions"] == d["trades"] == d["curve"] == []
    assert not d["persistent_execution"] and d["read_only"]
    assert d["mark"]["source"] == "SYNTHETIC_OFFLINE_NOT_MARKET_DATA"
    assert {
        w["ticker"] for w in d["decision"]["result"]["response"]["watchlist_candidates"]
    } == {"PETR4", "ITUB4"}
    assert [t["kind"] for t in d["timeline"]] == [
        "Contexto preparado",
        "Inferência concluída",
        "Validação",
    ]
    with pytest.raises(ValueError):
        api.global_snapshot(V1)
    assert all(r["mode"] != "SYNTHETIC_DEMO" for r in api.catalog()["records"])


@pytest.mark.parametrize(
    "query",
    [
        {"wallet": "../state.json"},
        {"wallet": "h2:unknown"},
        {"wallet": "h2:ai"},
        {"wallet": "global:../../x"},
        {"wallet": "global:" + V1},
        {"wallet": "h2:ai", "execute": "true"},
        {"wallet": []},
        {"wallet": "x" * 101},
    ],
)
def test_trust_boundary(query):
    with pytest.raises(ValueError):
        api.get(query)
