"""Strategist Agent: combines all outputs into final intelligence."""

from datetime import datetime, timezone

from utils.logger import ExecutionLogger
from utils.models import AgentArgument, FinalIntelligenceReport, MarketSnapshot, RiskAssessment


class StrategistAgent:
    """Agent responsible for final thesis selection and confidence."""

    def __init__(self, logger: ExecutionLogger) -> None:
        self.logger = logger

    def run(
        self,
        market: MarketSnapshot,
        risk: RiskAssessment,
        bull_argument: AgentArgument,
        bear_argument: AgentArgument,
        oracle_narrative: str,
    ) -> FinalIntelligenceReport:
        """Pick strongest thesis and compute final confidence."""
        self.logger.log("Strategist Agent", "Synthesizing final intelligence report...")
        self.logger.log("Strategist Agent", "Combining swarm outputs for final verdict.")

        score_gap = abs(bull_argument.score - bear_argument.score)
        base_confidence = 55 + int(score_gap / 2)

        if risk.risk_level == "High":
            base_confidence -= 8
        elif risk.risk_level == "Low":
            base_confidence += 6

        confidence_score = max(1, min(100, base_confidence))

        if bull_argument.score >= bear_argument.score:
            strongest_thesis = "Bullish"
            reasoning = (
                f"Bull thesis outranked bear thesis ({bull_argument.score:.1f} vs {bear_argument.score:.1f}). "
                f"Risk context is {risk.risk_level.lower()}, and Oracle narrative supports cautious upside interpretation."
            )
        else:
            strongest_thesis = "Bearish"
            reasoning = (
                f"Bear thesis outranked bull thesis ({bear_argument.score:.1f} vs {bull_argument.score:.1f}). "
                f"Risk context is {risk.risk_level.lower()}, and Oracle highlights downside pressure."
            )

        if "Mixed" in oracle_narrative:
            confidence_score = max(1, confidence_score - 6)

        intelligence_score, intelligence_score_explanation = self._compute_intelligence_score(
            market=market,
            risk=risk,
            oracle_narrative=oracle_narrative,
        )

        self.logger.log(
            "Strategist Agent",
            f"Final thesis: {strongest_thesis} with confidence {confidence_score}/100.",
        )
        self.logger.log(
            "Strategist Agent",
            f"AI Intelligence Score generated: {intelligence_score}/100.",
        )

        executive_recommendation, strongest_signals, biggest_risks, actionable_insight = (
            self._build_executive_recommendation(
                market=market,
                risk=risk,
                strongest_thesis=strongest_thesis,
                confidence_score=confidence_score,
                intelligence_score=intelligence_score,
                bull_argument=bull_argument,
                bear_argument=bear_argument,
            )
        )
        self.logger.log("Strategist Agent", "Executive recommendation drafted for operator action.")

        return FinalIntelligenceReport(
            coin_name=market.coin_name,
            strongest_thesis=strongest_thesis,
            confidence_score=confidence_score,
            intelligence_score=intelligence_score,
            intelligence_score_explanation=intelligence_score_explanation,
            strategist_reasoning=reasoning,
            executive_recommendation=executive_recommendation,
            strongest_signals=strongest_signals,
            biggest_risks=biggest_risks,
            actionable_insight=actionable_insight,
            timestamp_utc=datetime.now(timezone.utc),
        )

    def _compute_intelligence_score(
        self,
        market: MarketSnapshot,
        risk: RiskAssessment,
        oracle_narrative: str,
    ) -> tuple[int, str]:
        """Generate a 1-100 intelligence score from key market dimensions."""
        sentiment_score = self._sentiment_score_from_oracle(oracle_narrative=oracle_narrative)
        volatility_score = max(0, min(100, 100 - int(risk.volatility_score)))
        trend_strength_score = self._trend_strength_score(market=market)
        market_activity_score = self._market_activity_score(market=market)

        # Weighted blend keeps behavior practical and easy to understand.
        weighted_score = (
            sentiment_score * 0.30
            + volatility_score * 0.25
            + trend_strength_score * 0.25
            + market_activity_score * 0.20
        )
        final_score = max(1, min(100, int(round(weighted_score))))

        explanation = (
            f"Sentiment={sentiment_score}, Volatility-Stability={volatility_score}, "
            f"Trend-Strength={trend_strength_score}, Market-Activity={market_activity_score}"
        )
        return final_score, explanation

    def _sentiment_score_from_oracle(self, oracle_narrative: str) -> int:
        """Convert Oracle sentiment wording into a simple score."""
        lowered_narrative = oracle_narrative.lower()
        if "bullish" in lowered_narrative:
            return 75
        if "bearish" in lowered_narrative:
            return 40
        return 58

    def _trend_strength_score(self, market: MarketSnapshot) -> int:
        """Score trend strength using 24h change and trending flag."""
        score = min(100, int(abs(market.change_24h_percent) * 5))
        if market.is_trending:
            score = min(100, score + 20)
        return max(1, score)

    def _market_activity_score(self, market: MarketSnapshot) -> int:
        """Score market activity using volume to market cap ratio."""
        if market.market_cap_usd <= 0:
            return 1
        activity_ratio = market.volume_24h_usd / market.market_cap_usd
        score = min(100, int(activity_ratio * 250))
        return max(1, score)

    def _build_executive_recommendation(
        self,
        market: MarketSnapshot,
        risk: RiskAssessment,
        strongest_thesis: str,
        confidence_score: int,
        intelligence_score: int,
        bull_argument: AgentArgument,
        bear_argument: AgentArgument,
    ) -> tuple[str, list[str], list[str], str]:
        """Create concise executive output for decision-makers."""
        strongest_signals = [
            f"Debate edge: {strongest_thesis} thesis score spread is {abs(bull_argument.score - bear_argument.score):.1f}.",
            f"Market direction signal: 24h price move is {market.change_24h_percent:.2f}%.",
            f"Participation signal: 24h volume is ${market.volume_24h_usd:,.0f}.",
        ]
        if market.is_trending:
            strongest_signals.append("Trend signal: asset is currently trending on CoinGecko.")

        biggest_risks = [
            f"Volatility risk remains {risk.risk_level.lower()} (score {risk.volatility_score:.2f}).",
            "Fast sentiment reversals can invalidate short-term thesis quickly.",
        ]
        if risk.risk_level == "High":
            biggest_risks.append("High-volatility regime can trigger sharp liquidation cascades.")
        else:
            biggest_risks.append("Liquidity shocks from macro headlines can still cause abrupt repricing.")

        executive_recommendation = (
            f"{strongest_thesis} bias with controlled execution. "
            f"Confidence {confidence_score}/100 and intelligence quality {intelligence_score}/100."
        )

        if strongest_thesis == "Bullish":
            actionable_insight = "Favor staggered entries on pullbacks and define invalidation below recent support."
        else:
            actionable_insight = "Favor reduced exposure or hedged positioning until volatility and sentiment stabilize."

        return executive_recommendation, strongest_signals, biggest_risks, actionable_insight
