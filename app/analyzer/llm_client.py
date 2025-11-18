

import os
from dotenv import load_dotenv
import google.generativeai as genai
from app.models.responses import Opportunity

load_dotenv()


class LLMClient:
  

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing in environment variables.")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-pro")

    async def summarize_opportunities(self, sector: str, opportunities: list[Opportunity]):
     

       
        formatted_ops = "\n".join([
            f"- {o.ticker}: Signal={o.signal}, Score={o.score}"
            for o in opportunities
        ])

        prompt = f"""
        You are an expert Indian stock market analyst.

        Generate a short, crisp sector analysis based on computed trading signals.

        Sector: {sector}

        Opportunities:
        {formatted_ops}

        Provide:
        - 3–4 strongest opportunities
        - Why they look good now (technical/market reasoning)
        - Risk sentiment (low/medium/high)
        - Short-term outlook (1–2 weeks)
        Keep the answer concise and human-readable.
        """

        response = self.model.generate_content(prompt)

        return response.text
