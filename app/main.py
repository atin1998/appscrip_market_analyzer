

from fastapi import FastAPI, Depends,Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from app.models.requests import AnalyzeRequest
from app.models.responses import AnalysisResponse
from app.utils.rate_limit import verify_api_key
from app.analyzer.sector_analyzer import SectorAnalyzer
from app.analyzer.fetch_data_random import DataFetcher
from app.analyzer.llm_client import LLMClient
import io
import time

app = FastAPI(title="Sector Analyzer API", version="1.0")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)


data_fetcher = DataFetcher()
llm_client = LLMClient()
analyzer = SectorAnalyzer(data_fetcher, llm_client)


@app.post("/sector/analyze-md")
async def analyze_sector_md(
    req: AnalyzeRequest,
    api_key: str = Depends(verify_api_key)
):

    result = await analyzer.analyze(req)


    md = []
    md.append(f"# Sector Analysis Report: {result.sector.capitalize()}\n")
    
    md.append("## Summary\n")
    md.append(result.summary + "\n")

    md.append("## Opportunities\n")
    for o in result.opportunities:
        md.append(f"- **{o.ticker}** → {o.signal} (confidence: {o.confidence})  \n"
                  f"  Reason: {o.reason}\n")

    md.append("\n## Metadata\n")
    md.append(f"- Days analyzed: {result.metadata['days']}\n")
    md.append(f"- Tickers: {', '.join(result.metadata['tickers'])}\n")
    md.append(f"- Generated at: {time.ctime(result.generated_at)}\n")

    md_text = "\n".join(md)

    
    file_stream = io.BytesIO(md_text.encode("utf-8"))

   
    return StreamingResponse(
        file_stream,
        media_type="text/markdown",
        headers={
            "Content-Disposition": "attachment; filename=sector_report.md"
        }
    )


@app.get("/health")
async def health():
    return {"status": "ok"}
