
import pandas as pd
import numpy as np
import asyncio


class DataFetcher:
   

    async def fetch_ohlcv_for_ticker(self, ticker: str, days: int) -> pd.DataFrame:
       
        rng = pd.date_range(end=pd.Timestamp.now(), periods=days, freq='B')
        np.random.seed(abs(hash(ticker)) % (2**32))

        steps = np.random.normal(loc=0.0005, scale=0.02, size=len(rng))
        price = 100 * np.cumprod(1 + steps)

        df = pd.DataFrame({"date": rng, "close": price})
        df.set_index("date", inplace=True)
        return df

    async def fetch_sector_data(self, tickers, days):
        tasks = [self.fetch_ohlcv_for_ticker(t, days) for t in tickers]
        results = await asyncio.gather(*tasks)
        return {t: r for t, r in zip(tickers, results)}
