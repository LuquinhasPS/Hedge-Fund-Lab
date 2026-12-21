"""Price and indicator queries shared by command-line strategies."""
import logging
from typing import cast

import pandas as pd

from src.db.connection import get_session
from src.pipeline.transform import DataTransformer
from src.db.models import Ativo, CotacaoDiaria, IndicadorTecnico

logger = logging.getLogger(__name__)


def read_ticker_from_db(ticker: str) -> pd.DataFrame | None:
    """Lê cotações + indicadores de um ticker do banco como DataFrame."""
    try:
        with get_session() as session:
            ativo = session.query(Ativo).filter(Ativo.ticker == ticker).first()
            if ativo is None:
                logger.warning("Ticker %s não encontrado no banco", ticker)
                return None

            cots = (
                session.query(CotacaoDiaria)
                .filter(CotacaoDiaria.ativo_id == ativo.id)
                .order_by(CotacaoDiaria.data)
                .all()
            )
            if not cots:
                logger.warning("Nenhuma cotação para %s", ticker)
                return None

            rows = []
            for c in cots:
                rows.append(
                    {
                        "data": c.data,
                        "fechamento": c.fechamento,
                        "abertura": c.abertura,
                        "maxima": c.maxima,
                        "minima": c.minima,
                        "volume": c.volume,
                    }
                )

            df = cast(pd.DataFrame, pd.DataFrame(rows).set_index("data"))
            df.index = pd.DatetimeIndex(df.index)
            df.sort_index(inplace=True)

            dup_count = df.index.duplicated(keep="last").sum()
            if dup_count:
                logger.info("  %s: removendo %d linhas duplicadas", ticker, dup_count)
                df = cast(pd.DataFrame, df[~df.index.duplicated(keep="last")])

            inds = (
                session.query(IndicadorTecnico)
                .filter(IndicadorTecnico.ativo_id == ativo.id)
                .order_by(IndicadorTecnico.data)
                .all()
            )
            if inds:
                ind_rows = []
                for ind in inds:
                    ind_rows.append(
                        {
                            "data": ind.data,
                            "sma_50": ind.sma_50,
                            "sma_200": ind.sma_200,
                            "bb_upper": ind.bb_upper,
                            "bb_middle": ind.bb_middle,
                            "bb_lower": ind.bb_lower,
                            "rsi": ind.rsi,
                            "macd": ind.macd,
                            "macd_sinal": ind.macd_sinal,
                        }
                    )
                df_inds = cast(
                    pd.DataFrame, pd.DataFrame(ind_rows).set_index("data")
                )
                df_inds.index = pd.DatetimeIndex(df_inds.index)
                dup_ind = df_inds.index.duplicated(keep="last").sum()
                if dup_ind:
                    df_inds = cast(
                        pd.DataFrame,
                        df_inds[~df_inds.index.duplicated(keep="last")],
                    )
                df = cast(pd.DataFrame, df.join(df_inds))

            transformer = DataTransformer()
            has_indicators = "sma_50" in df.columns and bool(
                cast(pd.Series, df["sma_50"]).notna().any()
            )
            if not has_indicators:
                logger.info(
                    "  %s: calculando indicadores (SMA, BB, RSI, MACD)...", ticker
                )
                df = cast(pd.DataFrame, transformer.calculate_indicators(df))
            else:
                logger.info("  %s: indicadores já existentes no banco", ticker)

            # Loga período
            logger.info(
                "  %s: período %s → %s  (%d pregões)",
                ticker,
                pd.Timestamp(str(df.index[0])).date(),
                pd.Timestamp(str(df.index[-1])).date(),
                len(df),
            )
            return df

    except Exception as exc:
        logger.error("Erro ao ler %s do banco: %s", ticker, exc)
        return None
