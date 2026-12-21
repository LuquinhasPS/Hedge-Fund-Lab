"""Presentation-only views over existing ledgers. No persistence or execution."""

from datetime import datetime, timezone

import platform_api as platform


def catalog():
    records = platform.global_records()
    official = [r for r in records if r.get("mode") == "CONSULTATIVE_SANDBOX"]
    return {
        "wallets": [
            {
                "id": "global:" + r["id"],
                "label": "Global PM V2 · snapshot " + r["id"][:12] + "…",
                "classification": "OFFICIAL_HYPOTHETICAL_SNAPSHOT",
            }
            for r in official
            if r.get("identity", "").endswith("-V2")
        ],
        "records": official,
        "read_only": True,
        "observed_at": datetime.now(timezone.utc).isoformat(),
    }


def event(kind, session, at, status, evidence, sha=None):
    return {
        "kind": kind,
        "session": session,
        "at": at,
        "status": status,
        "evidence": evidence,
        "sha256": sha,
    }


def global_snapshot(record_id):
    d = platform.public_global(record_id)
    if d.get("mode") != "CONSULTATIVE_SANDBOX" or not d["identity"].endswith("-V2"):
        raise ValueError("not_an_official_v2_snapshot")
    p, r = d["portfolio"], d.get("result") or {}
    evidence = "/api/platform/global?id=" + record_id
    timeline = [
        event(
            "Contexto preparado",
            d["valuation_session"],
            d["created_at"],
            "SNAPSHOT",
            evidence,
            d["context_sha256"],
        )
    ]
    if r:
        timeline.extend(
            [
                event(
                    "Inferência concluída",
                    d["valuation_session"],
                    r["completed_at"],
                    r["status"],
                    evidence,
                    r["sha256"],
                ),
                event(
                    "Validação",
                    d["valuation_session"],
                    r["validation_at"],
                    r["validation"]["status"],
                    evidence,
                    r["validation"]["sha256"],
                ),
            ]
        )
    return {
        "id": "global:" + record_id,
        "label": "Global PM V2 · snapshot hipotético",
        "identity": d["identity"],
        "classification": "OFFICIAL_HYPOTHETICAL_SNAPSHOT",
        "available": True,
        "persistent_execution": False,
        "source": evidence,
        "limitation": "Fotografia hipotética persistida usada pelo gestor. Este snapshot não registra operações paper. O novo ledger está qualificado somente com dados sintéticos isolados. "
        "Novas sessões não são atualizadas automaticamente; execução financeira indisponível.",
        "summary": {
            "initial_capital": p["initial_capital"],
            "equity": p["equity"],
            "cash": p["cash"]["available"],
            "reserved": p["cash"]["reserved"],
            "receivable": p["cash"]["receivable"],
            "exposure": p["exposure"],
            "realized_pnl": p["realized_pnl"],
            "unrealized_pnl": p["unrealized_pnl"],
            "costs": p["costs"],
            "pnl": str(
                platform.b.dec(p["equity"]) - platform.b.dec(p["initial_capital"])
            ),
            "drawdown": None,
            "volatility": None,
            "invested": str(
                sum(
                    (
                        platform.b.dec(pos["market_value"])
                        for pos in p["positions"].values()
                    ),
                    platform.b.ZERO,
                )
            ),
        },
        # The snapshot is authoritative only about its own holdings, never future fills.
        "positions": [
            {"ticker": t, **pos}
            for t, pos in p["positions"].items()
            if float(pos["quantity"]) > 0
        ],
        "allocation": [
            {"asset": t, "value": pos["market_value"], "weight": pos["weight"]}
            for t, pos in p["positions"].items()
        ]
        + [
            {
                "asset": "Caixa liquidado",
                "value": p["cash"]["settled"],
                "weight": str(
                    platform.b.dec(p["cash_weight"])
                    - platform.b.dec(p["receivable_weight"])
                ),
            },
            {
                "asset": "Recebíveis",
                "value": p["cash"]["receivable"],
                "weight": p["receivable_weight"],
            },
        ],
        "mark": d["marks"],
        "curve": [],
        "trades": [],
        "future": [],
        "timeline": timeline,
        "decision": d,
        "operation_status": "SEM_EXECUCAO_FINANCEIRA",
        "authorization_status": "Nenhuma autorização financeira neste snapshot",
    }


def get(query):
    if not query:
        return catalog()
    if set(query) != {"wallet"}:
        raise ValueError("invalid_monitoring_query")
    wallet = query["wallet"]
    if not isinstance(wallet, str) or len(wallet) > 100:
        raise ValueError("invalid_wallet")
    if wallet.startswith("global:") and platform.ID2.fullmatch(wallet[7:]):
        result = global_snapshot(wallet[7:])
    else:
        raise ValueError("invalid_wallet")
    return {
        **result,
        "read_only": True,
        "observed_at": datetime.now(timezone.utc).isoformat(),
    }
