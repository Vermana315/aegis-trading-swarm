"""Shared data models used across the Aegis swarm."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class MarketSnapshot:
    """Structured market data fetched by the Scout agent."""

    coin_id: str
    coin_symbol: str
    coin_name: str
    current_price_usd: float
    change_24h_percent: float
    volume_24h_usd: float
    market_cap_usd: float
    is_trending: bool
    fetched_at_utc: datetime


@dataclass
class RiskAssessment:
    """Risk output produced by the Sentinel agent."""

    risk_level: str
    volatility_score: float
    unusual_movement_reason: str


@dataclass
class AgentArgument:
    """Debate argument used by Bull and Bear agents."""

    thesis: str
    score: float
    supporting_points: List[str] = field(default_factory=list)


@dataclass
class FinalIntelligenceReport:
    """Final output produced by the Strategist agent."""

    coin_name: str
    strongest_thesis: str
    confidence_score: int
    intelligence_score: int
    intelligence_score_explanation: str
    strategist_reasoning: str
    executive_recommendation: str
    timestamp_utc: str
    strongest_signals: List[str] = field(default_factory=list)
    biggest_risks: List[str] = field(default_factory=list)
    actionable_insight: str = ""
