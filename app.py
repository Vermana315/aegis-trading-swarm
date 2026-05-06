"""Aegis: Autonomous Trading Research Swarm Streamlit app."""

from datetime import datetime, timezone

import streamlit as st

from agents import BearAgent, BullAgent, OracleAgent, ScoutAgent, SentinelAgent, StrategistAgent
from utils.coingecko_client import CoinGeckoClient
from utils.config import load_settings
from utils.logger import ExecutionLogger
from utils.report_writer import build_markdown_report, save_report


def inject_custom_styles() -> None:
    """Add a modern AI dashboard look with lightweight custom CSS."""
    st.markdown(
        """
        <style>
        .stApp {
            background: radial-gradient(circle at top, #101a34 0%, #0a0f1f 55%, #070b16 100%);
            color: #e6edf7;
        }
        .block-container {
            max-width: 1200px;
            padding-top: 1.6rem;
            padding-bottom: 3rem;
        }
        h1, h2, h3, h4 {
            letter-spacing: 0.2px;
            color: #f2f7ff;
        }
        p, li, label, .stCaption {
            color: #c8d5eb;
        }
        .section-divider {
            height: 1px;
            background: linear-gradient(90deg, rgba(95,165,255,0.15), rgba(95,165,255,0.75), rgba(95,165,255,0.15));
            margin: 1.4rem 0 1.3rem 0;
        }
        .glass-card {
            border: 1px solid rgba(121, 162, 255, 0.28);
            border-radius: 14px;
            padding: 1rem 1.15rem;
            background: rgba(14, 24, 48, 0.72);
            box-shadow: 0 10px 24px rgba(0, 0, 0, 0.24);
        }
        .agent-card {
            border: 1px solid rgba(109, 160, 255, 0.30);
            border-radius: 12px;
            padding: 0.95rem 1rem;
            background: rgba(15, 25, 45, 0.8);
            margin-bottom: 0.75rem;
            min-height: 120px;
        }
        .agent-card-title {
            font-size: 0.95rem;
            font-weight: 700;
            color: #e5efff;
            margin-bottom: 0.35rem;
        }
        .agent-card-text {
            font-size: 0.88rem;
            line-height: 1.5;
            color: #c9d7ef;
        }
        .oracle-box {
            border-left: 5px solid #5fa5ff;
            border-radius: 10px;
            padding: 0.9rem 1rem;
            background: rgba(95, 165, 255, 0.12);
            line-height: 1.6;
        }
        .confidence-wrap {
            margin-top: 0.3rem;
            margin-bottom: 0.25rem;
        }
        .confidence-track {
            width: 100%;
            border-radius: 999px;
            height: 16px;
            background: rgba(255, 255, 255, 0.14);
            overflow: hidden;
        }
        .confidence-fill {
            height: 100%;
            border-radius: 999px;
        }
        .confidence-text {
            margin-top: 0.4rem;
            font-size: 0.95rem;
            color: #d7e5ff;
        }
        .debate-title {
            font-size: 1.05rem;
            font-weight: 700;
            margin-bottom: 0.35rem;
        }
        .debate-score {
            color: #9bc1ff;
            font-size: 0.92rem;
            margin-bottom: 0.65rem;
        }
        .bull-accent {
            border-top: 3px solid #49d17d;
        }
        .bear-accent {
            border-top: 3px solid #ff8c8c;
        }
        .terminal-shell {
            background: #04070f;
            border: 1px solid rgba(100, 255, 180, 0.35);
            border-radius: 12px;
            padding: 0.9rem 1rem;
            margin-bottom: 0.45rem;
            color: #7bf5b5;
            font-family: "SFMono-Regular", Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
            font-size: 0.86rem;
        }
        .report-box {
            border: 1px dashed rgba(142, 178, 255, 0.45);
            border-radius: 10px;
            padding: 0.9rem 1rem;
            background: rgba(9, 15, 29, 0.55);
        }
        @media (max-width: 900px) {
            .block-container {
                padding-top: 1.1rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .glass-card {
                padding: 0.9rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def get_score_color(score: int) -> str:
    """Map a 1-100 score to color bands for visual clarity."""
    if score < 40:
        return "#ff6b6b"  # red
    if score < 70:
        return "#f4c95d"  # amber
    return "#49d17d"  # green


def render_score_meter(title: str, score: int) -> None:
    """Render a reusable color-coded meter for dashboard scores."""
    color = get_score_color(score)
    st.markdown(
        f"""
        <div class="confidence-wrap">
            <div class="confidence-track">
                <div class="confidence-fill" style="width: {score}%; background: {color};"></div>
            </div>
            <div class="confidence-text">{title}: <strong>{score}/100</strong></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_divider() -> None:
    """Render a reusable visual section divider."""
    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)


def render_agent_summary_cards(results: dict) -> None:
    """Show one polished card per agent to strengthen swarm feel."""
    market = results["market_snapshot"]
    risk = results["risk_assessment"]
    final_report = results["final_report"]
    cards = st.columns(3)

    with cards[0]:
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-card-title">Scout Agent</div>
                <div class="agent-card-text">
                    Tracked <strong>{market.coin_name}</strong> at <strong>${market.current_price_usd:,.4f}</strong>.<br/>
                    24h change: <strong>{market.change_24h_percent:.2f}%</strong><br/>
                    Trending: <strong>{"Yes" if market.is_trending else "No"}</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-card-title">Sentinel Agent</div>
                <div class="agent-card-text">
                    Risk level: <strong>{risk.risk_level}</strong><br/>
                    Volatility score: <strong>{risk.volatility_score:.2f}</strong><br/>
                    {risk.unusual_movement_reason}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with cards[1]:
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-card-title">Oracle Agent</div>
                <div class="agent-card-text">
                    Generated AI market narrative and sentiment interpretation based on Scout and Sentinel context.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-card-title">Bull Agent</div>
                <div class="agent-card-text">
                    Bull score: <strong>{results["bull_argument"].score:.1f}</strong><br/>
                    Built upside thesis for momentum continuation.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with cards[2]:
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-card-title">Bear Agent</div>
                <div class="agent-card-text">
                    Bear score: <strong>{results["bear_argument"].score:.1f}</strong><br/>
                    Built downside thesis for risk and sell pressure.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-card-title">Strategist Agent</div>
                <div class="agent-card-text">
                    Final thesis: <strong>{final_report.strongest_thesis}</strong><br/>
                    Confidence: <strong>{final_report.confidence_score}/100</strong><br/>
                    AI Intelligence Score: <strong>{final_report.intelligence_score}/100</strong>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def run_swarm_analysis(coin_query: str) -> dict:
    """Run all agents in sequence and return combined outputs."""
    logger = ExecutionLogger()
    settings = load_settings()

    logger.log("System", "Boot sequence engaged. Initializing Aegis autonomous swarm.")
    coingecko_client = CoinGeckoClient(base_url=settings.coingecko_base_url)

    scout_agent = ScoutAgent(client=coingecko_client, logger=logger)
    sentinel_agent = SentinelAgent(logger=logger)
    oracle_agent = OracleAgent(gemini_api_key=settings.gemini_api_key, logger=logger)
    bull_agent = BullAgent(logger=logger)
    bear_agent = BearAgent(logger=logger)
    strategist_agent = StrategistAgent(logger=logger)

    logger.log("System", "Dispatching Scout Agent to collect live market telemetry.")
    market_snapshot = scout_agent.run(coin_query=coin_query)

    logger.log("System", "Dispatching Sentinel Agent to evaluate volatility threats.")
    risk_assessment = sentinel_agent.run(market=market_snapshot)

    logger.log("System", "Dispatching Oracle Agent for sentiment and behavioral read.")
    oracle_narrative = oracle_agent.run(market=market_snapshot, risk=risk_assessment)

    logger.log("System", "Launching Bull/Bear debate chamber for thesis construction.")
    bull_argument = bull_agent.run(market=market_snapshot, risk=risk_assessment)
    bear_argument = bear_agent.run(market=market_snapshot, risk=risk_assessment)

    logger.log("System", "Dispatching Strategist Agent for verdict fusion and confidence scoring.")
    final_report = strategist_agent.run(
        market=market_snapshot,
        risk=risk_assessment,
        bull_argument=bull_argument,
        bear_argument=bear_argument,
        oracle_narrative=oracle_narrative,
    )

    logger.log("System", "Swarm execution complete. Intelligence package ready.")
    return {
        "market_snapshot": market_snapshot,
        "risk_assessment": risk_assessment,
        "oracle_narrative": oracle_narrative,
        "bull_argument": bull_argument,
        "bear_argument": bear_argument,
        "final_report": final_report,
        "logs": logger.dump(),
    }


def render_header() -> None:
    """Render app title and purpose."""
    st.set_page_config(page_title="Aegis Swarm", page_icon="🛡️", layout="wide")
    inject_custom_styles()
    st.title("🛡️ Aegis — Autonomous Trading Research Swarm")
    st.caption(
        "AI-native crypto intelligence platform with multi-agent reasoning, debate, and final strategy verdict."
    )


def render_input_panel() -> str:
    """Render coin input controls and return selected coin."""
    with st.container(border=True):
        st.subheader("Mission Control")
        st.write("Enter a coin, launch the swarm, and review the autonomous intelligence report.")
        input_columns = st.columns([3, 1])
        with input_columns[0]:
            coin_query = st.text_input(
                "Enter coin name or symbol",
                value="bitcoin",
                help="Examples: bitcoin, ethereum, solana, dogecoin",
            )
        with input_columns[1]:
            st.markdown("<div style='height: 1.8rem;'></div>", unsafe_allow_html=True)
            run_analysis = st.button("Launch Autonomous Analysis", type="primary", use_container_width=True)
        return coin_query.strip(), run_analysis


def render_results(results: dict) -> None:
    """Render all analysis sections in a modern dashboard style."""
    market = results["market_snapshot"]
    risk = results["risk_assessment"]
    final_report = results["final_report"]

    st.markdown("## Swarm Intelligence Output")
    render_section_divider()
    render_agent_summary_cards(results)
    render_section_divider()

    metric_columns = st.columns(5)
    metric_columns[0].metric("Price (USD)", f"${market.current_price_usd:,.4f}")
    metric_columns[1].metric("24h Change", f"{market.change_24h_percent:.2f}%")
    metric_columns[2].metric("24h Volume", f"${market.volume_24h_usd:,.0f}")
    metric_columns[3].metric("Market Cap", f"${market.market_cap_usd:,.0f}")
    metric_columns[4].metric("Risk Level", risk.risk_level)

    meter_columns = st.columns(2)
    with meter_columns[0]:
        st.markdown("### Confidence Meter")
        render_score_meter("Strategist Confidence", final_report.confidence_score)
    with meter_columns[1]:
        st.markdown("### AI Intelligence Score")
        render_score_meter("AI Intelligence Score", final_report.intelligence_score)

    st.caption(f"Score Drivers: {final_report.intelligence_score_explanation}")
    render_section_divider()

    st.markdown("### Oracle Narrative")
    st.markdown(
        f'<div class="oracle-box">{results["oracle_narrative"]}</div>',
        unsafe_allow_html=True,
    )
    render_section_divider()

    st.markdown("### Debate Chamber")
    debate_columns = st.columns(2)
    with debate_columns[0]:
        st.markdown('<div class="glass-card bull-accent">', unsafe_allow_html=True)
        st.markdown('<div class="debate-title">🐂 Bull Agent</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="debate-score">Score: <strong>{results["bull_argument"].score:.1f}</strong></div>',
            unsafe_allow_html=True,
        )
        st.write(results["bull_argument"].thesis)
        for point in results["bull_argument"].supporting_points:
            st.write(f"- {point}")
        st.markdown("</div>", unsafe_allow_html=True)
    with debate_columns[1]:
        st.markdown('<div class="glass-card bear-accent">', unsafe_allow_html=True)
        st.markdown('<div class="debate-title">🐻 Bear Agent</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="debate-score">Score: <strong>{results["bear_argument"].score:.1f}</strong></div>',
            unsafe_allow_html=True,
        )
        st.write(results["bear_argument"].thesis)
        for point in results["bear_argument"].supporting_points:
            st.write(f"- {point}")
        st.markdown("</div>", unsafe_allow_html=True)

    render_section_divider()

    st.markdown("### Strategist Verdict")
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="debate-title">Final Verdict: {final_report.strongest_thesis}</div>
            <div style="line-height: 1.6;">{final_report.strategist_reasoning}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="glass-card" style="margin-top: 0.7rem;">
            <div class="debate-title">Executive Recommendation</div>
            <div style="line-height: 1.6;"><strong>{final_report.executive_recommendation}</strong></div>
            <div style="margin-top: 0.65rem;"><strong>Strongest Signals</strong></div>
            <div style="line-height: 1.6;">{"<br/>".join([f"- {signal}" for signal in final_report.strongest_signals])}</div>
            <div style="margin-top: 0.65rem;"><strong>Biggest Risks</strong></div>
            <div style="line-height: 1.6;">{"<br/>".join([f"- {risk_item}" for risk_item in final_report.biggest_risks])}</div>
            <div style="margin-top: 0.65rem;"><strong>Actionable Insight</strong></div>
            <div style="line-height: 1.6;">{final_report.actionable_insight}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_section_divider()
    st.markdown("### Terminal Logs")
    st.markdown('<div class="terminal-shell">aegis@swarm:~$ tail -f agent_execution.log</div>', unsafe_allow_html=True)
    st.code(results["logs"], language="text")


def render_save_section(results: dict) -> None:
    """Build markdown and allow saving report locally."""
    market = results["market_snapshot"]
    risk = results["risk_assessment"]
    oracle_narrative = results["oracle_narrative"]
    bull_argument = results["bull_argument"]
    bear_argument = results["bear_argument"]
    final_report = results["final_report"]

    report_markdown = build_markdown_report(
        market=market,
        risk=risk,
        oracle_narrative=oracle_narrative,
        bull_argument=bull_argument,
        bear_argument=bear_argument,
        final_report=final_report,
    )

    st.markdown("### Intelligence Report Preview")
    st.markdown(
        '<div class="report-box">Generated report includes data snapshot, risk analysis, debate, and strategist verdict.</div>',
        unsafe_allow_html=True,
    )
    with st.expander("View Generated Markdown Report", expanded=False):
        st.markdown(report_markdown)

    if st.button("Save Report to /reports", use_container_width=True):
        saved_path = save_report(report_markdown=report_markdown, coin_symbol=market.coin_symbol)
        st.success(f"Report saved: {saved_path}")


def main() -> None:
    """App entrypoint."""
    render_header()
    coin_query, run_analysis = render_input_panel()

    st.caption(f"Session UTC Time: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}")

    if run_analysis:
        if not coin_query:
            st.error("Please enter a valid coin name or symbol.")
            return

        try:
            with st.spinner("Swarm agents are researching the market..."):
                results = run_swarm_analysis(coin_query=coin_query)

            render_results(results)
            render_save_section(results)
        except Exception as error:  # noqa: BLE001
            st.error(f"Autonomous swarm failed: {error}")
            st.info("Tip: check API keys and internet connection, then retry.")


if __name__ == "__main__":
    main()
