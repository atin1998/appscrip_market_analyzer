

import time
from fastapi import HTTPException

from app.models.responses import AnalysisResponse, Opportunity
from app.analyzer.signals import compute_indicators, generate_signal
from app.utils.sessions import new_session

SECTOR_TICKERS = {
    "technology": ["INFY.NS", "TCS.NS", "WIPRO.NS"],
    "pharmaceuticals": ["SUNPHARMA.NS", "CIPLA.NS", "DRREDDY.NS"],
    "banking": ["HDFCBANK.NS", "ICICIBANK.NS", "SBI.NS"],
    "auto": ["MARUTI.NS", "TATAMOTORS.NS", "BAJAJ-AUTO.NS"],
}


class SectorAnalyzer:

    def __init__(self, data_fetcher, llm_client):
        self.data_fetcher = data_fetcher
        self.llm_client = llm_client

    async def analyze(self, req):
        sector = req.sector.lower()

        if sector not in SECTOR_TICKERS:
            raise HTTPException(400, f"Unknown sector '{sector}'")

        tickers = SECTOR_TICKERS[sector]

        raw = await self.data_fetcher.fetch_sector_data(tickers, req.days)
        opportunities = []

        for t, df in raw.items():
            df2 = compute_indicators(df)
            signal, conf, reason = generate_signal(df2)
            opportunities.append(
                Opportunity(
                    ticker=t,
                    signal=signal,
                    confidence=conf,
                    reason=reason,
                )
            )

        opportunities.sort(key=lambda x: x.confidence, reverse=True)

     
        summary = await self.llm_client.summarize_opportunities(sector, opportunities)

        session_id = new_session("api_user")

        return AnalysisResponse(
            sector=sector,
            generated_at=time.time(),
            session_id=session_id,
            summary=summary,
            opportunities=opportunities,
            metadata={"tickers": tickers, "days": req.days},
        )
