"""Bull Agent: builds upside thesis."""

from utils.logger import ExecutionLogger
from utils.models import AgentArgument, MarketSnapshot, RiskAssessment


class BullAgent:
    """Agent responsible for the bullish case."""

    def __init__(self, logger: ExecutionLogger) -> None:
        self.logger = logger

    def run(self, market: MarketSnapshot, risk: RiskAssessment) -> AgentArgument:
        """Create bullish thesis with a practical confidence score."""
        self.logger.log("Bull Agent", "Constructing bullish thesis...")
        self.logger.log("Bull Agent", "Mapping momentum pathways for upside continuation.")

        score = 50.0
        points = []

        if market.change_24h_percent > 0:
            score += min(20, market.change_24h_percent)
            points.append("Positive 24h price momentum supports short-term optimism.")

        if market.is_trending:
            score += 12
            points.append("Coin is trending, indicating growing market attention.")

        if risk.risk_level == "Low":
            score += 10
            points.append("Lower volatility risk suggests cleaner upside continuation.")
        elif risk.risk_level == "High":
            score -= 8
            points.append("High volatility could interrupt bullish continuation.")

        score = max(1.0, min(100.0, score))
        thesis = (
            f"{market.coin_name} has a potential upside setup if momentum and attention persist."
        )

        self.logger.log("Bull Agent", f"Bullish score computed at {score:.2f}.")
        return AgentArgument(thesis=thesis, score=score, supporting_points=points)
