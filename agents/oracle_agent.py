"""Oracle Agent: Gemini-powered market narrative and sentiment analysis."""

import google.generativeai as genai

from utils.logger import ExecutionLogger
from utils.models import MarketSnapshot, RiskAssessment


class OracleAgent:
    """Agent responsible for AI narrative interpretation."""

    def __init__(self, gemini_api_key: str, logger: ExecutionLogger, model_name: str = "gemini-1.5-flash") -> None:
        self.gemini_api_key = gemini_api_key
        self.logger = logger
        self.model_name = model_name

    def run(self, market: MarketSnapshot, risk: RiskAssessment) -> str:
        """Generate bullish/bearish market narrative using Gemini."""
        self.logger.log("Oracle Agent", "Interpreting market psychology...")
        self.logger.log("Oracle Agent", "Preparing Gemini narrative request.")

        if not self.gemini_api_key:
            self.logger.log("Oracle Agent", "Missing GEMINI_API_KEY. Returning fallback narrative.")
            return (
                "Gemini API key is missing, so Oracle used fallback reasoning. "
                f"Current market shows {market.change_24h_percent:.2f}% 24h change with {risk.risk_level} risk."
            )

        try:
            genai.configure(api_key=self.gemini_api_key)
            model = genai.GenerativeModel(self.model_name)

            prompt = f"""
            You are Oracle Agent in an autonomous crypto intelligence swarm.
            Analyze this coin and produce a concise market narrative.

            Coin: {market.coin_name} ({market.coin_symbol.upper()})
            Current Price (USD): {market.current_price_usd}
            24h Change (%): {market.change_24h_percent}
            24h Volume (USD): {market.volume_24h_usd}
            Market Cap (USD): {market.market_cap_usd}
            Trending: {market.is_trending}
            Risk Level: {risk.risk_level}
            Volatility Score: {risk.volatility_score}

            Output format:
            - Sentiment: Bullish or Bearish or Mixed
            - Narrative: 4-6 lines in beginner-friendly language.
            """

            response = model.generate_content(prompt)
            narrative_text = (response.text or "").strip()

            if not narrative_text:
                narrative_text = "Oracle could not generate narrative text for this run."

            self.logger.log("Oracle Agent", "Gemini narrative generated successfully.")
            return narrative_text
        except Exception as error:  # noqa: BLE001
            self.logger.log("Oracle Agent", f"Gemini request failed: {error}")
            return (
                "Oracle encountered an API issue and switched to fallback narrative. "
                f"Market direction appears mixed with {risk.risk_level.lower()} risk conditions."
            )
