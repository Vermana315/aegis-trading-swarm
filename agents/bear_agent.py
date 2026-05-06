"""Bear Agent: builds downside thesis."""

from utils.logger import ExecutionLogger
from utils.models import AgentArgument, MarketSnapshot, RiskAssessment


class BearAgent:
    """Agent responsible for the bearish case."""

    def __init__(self, logger: ExecutionLogger) -> None:
        self.logger = logger

    def run(self, market: MarketSnapshot, risk: RiskAssessment) -> AgentArgument:
        """Create bearish thesis with a practical confidence score."""
        self.logger.log("Bear Agent", "Constructing bearish thesis...")
        self.logger.log("Bear Agent", "Mapping downside pathways and liquidation pressure.")

        score = 50.0
        points = []

        if market.change_24h_percent < 0:
            score += min(20, abs(market.change_24h_percent))
            points.append("Negative 24h movement indicates current selling pressure.")

        if risk.risk_level == "High":
            score += 12
            points.append("High volatility raises downside liquidation risk.")
        elif risk.risk_level == "Low":
            score -= 8
            points.append("Low volatility reduces immediate bearish urgency.")

        if market.is_trending:
            score += 4
            points.append("Trending status can also signal speculative overheating.")

        score = max(1.0, min(100.0, score))
        thesis = (
            f"{market.coin_name} may face downside pressure if volatility and uncertainty increase."
        )

        self.logger.log("Bear Agent", f"Bearish score computed at {score:.2f}.")
        return AgentArgument(thesis=thesis, score=score, supporting_points=points)
