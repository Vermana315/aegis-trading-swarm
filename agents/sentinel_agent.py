"""Sentinel Agent: computes volatility and risk level."""

from utils.logger import ExecutionLogger
from utils.models import MarketSnapshot, RiskAssessment


class SentinelAgent:
    """Agent responsible for market risk detection."""

    def __init__(self, logger: ExecutionLogger) -> None:
        self.logger = logger

    def run(self, market: MarketSnapshot) -> RiskAssessment:
        """Analyze volatility and produce a risk category."""
        self.logger.log("Sentinel Agent", "Detecting volatility anomalies...")
        self.logger.log("Sentinel Agent", "Stress-testing price and liquidity signals.")

        absolute_change = abs(market.change_24h_percent)
        volume_to_market_cap_ratio = (
            market.volume_24h_usd / market.market_cap_usd if market.market_cap_usd > 0 else 0.0
        )

        # Practical volatility score on a 0-100 scale.
        volatility_score = min(100.0, absolute_change * 4 + volume_to_market_cap_ratio * 100)

        if volatility_score < 30:
            risk_level = "Low"
        elif volatility_score < 65:
            risk_level = "Medium"
        else:
            risk_level = "High"

        unusual_movement_reason = (
            f"24h move is {market.change_24h_percent:.2f}% with "
            f"volume/market cap ratio at {volume_to_market_cap_ratio:.2f}."
        )

        self.logger.log(
            "Sentinel Agent",
            f"Risk level calculated: {risk_level} (score {volatility_score:.2f}).",
        )

        return RiskAssessment(
            risk_level=risk_level,
            volatility_score=volatility_score,
            unusual_movement_reason=unusual_movement_reason,
        )
