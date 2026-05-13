# Aegis - Autonomous Trading Research Swarm

Aegis is an AI-native crypto intelligence platform that simulates a real autonomous swarm of specialized agents.  
Instead of one generic chatbot answer, multiple agents collect data, debate outcomes, assess risk, and produce one strategic report.

## Why Autonomous Trading Intelligence Matters

Crypto markets move fast, and the amount of incoming information is overwhelming for manual analysis.  
Prices, volume shifts, macro news, on-chain narratives, and social sentiment can all change within minutes.

- **Information overload in crypto markets:** Human analysts cannot continuously process every signal across multiple coins and exchanges.
- **Importance of rapid AI synthesis:** AI systems can ingest structured market data and narrative context quickly, then summarize what matters now.
- **Autonomous market research workflows:** Specialized agents can run in sequence (data, risk, sentiment, debate, strategy) without constant manual intervention.
- **Reducing human analysis time:** Instead of spending hours gathering raw inputs, traders can review an already-structured intelligence brief in minutes.
- **AI-native operational leverage:** Teams can scale research output, respond faster to market shifts, and maintain consistency under high-volatility conditions.

## Why Aegis Feels Autonomous

- The `Scout Agent` gathers real-time market intelligence from CoinGecko.
- The `Sentinel Agent` evaluates volatility and flags risk.
- The `Oracle Agent` uses Gemini to generate a market narrative and sentiment context.
- The `Bull Agent` and `Bear Agent` run a thesis debate chamber.
- The `Strategist Agent` synthesizes all outputs into a final verdict with confidence score.
- Every step is logged and visible in a terminal-style panel.

## Tech Stack

- Python
- Streamlit
- Google Gemini API (`google-generativeai`)
- CoinGecko API (`requests`)
- `python-dotenv` for environment variables

## Project Structure

```text
aegis-trading-swarm/
├── agents/
│   ├── scout_agent.py
│   ├── sentinel_agent.py
│   ├── oracle_agent.py
│   ├── bull_agent.py
│   ├── bear_agent.py
│   └── strategist_agent.py
├── utils/
│   ├── config.py
│   ├── logger.py
│   ├── models.py
│   ├── coingecko_client.py
│   └── report_writer.py
├── reports/
├── app.py
├── requirements.txt
└── .env.example
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill values:

```env
GEMINI_API_KEY=your_gemini_api_key_here
COINGECKO_BASE_URL=https://api.coingecko.com/api/v3
```

4. Run the app:

```bash
streamlit run app.py
```

## How It Works (Simple)

1. User enters a coin name (for example, `bitcoin`).
2. Scout fetches market stats and trending status.
3. Sentinel calculates volatility risk (`Low`, `Medium`, `High`).
4. Oracle asks Gemini for sentiment and narrative.
5. Bull and Bear generate opposing market arguments.
6. Strategist picks the strongest thesis and assigns confidence (`1-100`).
7. System can save a timestamped markdown report in `reports/`.

## Key Features

- AI swarm style orchestration
- Debate chamber (Bull vs Bear)
- Confidence meter
- Terminal-style execution logs
- Timestamped markdown report export
- Beginner-friendly, modular Python code

## Architecture Explanation

- `app.py` handles Streamlit UI and orchestration flow.
- `agents/` contains one class per agent responsibility.
- `utils/` centralizes config, logging, models, API client, and report writing.
- Data is passed via small dataclasses to keep code readable and safe.
- Secrets are never hardcoded; environment variables are used.

## Simple Swarm Architecture Flow

`Scout Agent -> Sentinel Agent -> Oracle Agent -> Debate Chamber -> Strategist Agent`

### How Information Flows Through the Swarm

1. **Scout Agent**
   - Pulls live market intelligence (price, 24h change, volume, market cap, trending status).
   - Produces a structured market snapshot that becomes the input for all next agents.

2. **Sentinel Agent**
   - Reads the Scout snapshot and evaluates volatility risk.
   - Outputs risk level (`Low`, `Medium`, `High`) and volatility signals.

3. **Oracle Agent**
   - Uses Scout + Sentinel outputs as context.
   - Generates sentiment and market narrative (bullish/bearish/mixed interpretation).

4. **Debate Chamber (Bull Agent + Bear Agent)**
   - Bull Agent builds upside thesis from market and risk context.
   - Bear Agent builds downside thesis from the same context.
   - This creates a structured adversarial debate instead of one-sided reasoning.

5. **Strategist Agent**
   - Combines Scout data, Sentinel risk, Oracle narrative, and Bull/Bear scores.
   - Selects the strongest thesis and assigns:
     - confidence score
     - AI intelligence score
   - Produces the final intelligence verdict shown in the dashboard and report.

## 📹 Demo

👉 [Watch Demo on Loom](https://www.loom.com/share/8942b05713ed476ca973debf1ebc88ae)

## Future Roadmap

- Telegram alerts for high-risk and high-opportunity market events
- Portfolio intelligence for cross-asset risk and opportunity mapping
- Multi-coin swarm analysis in a single autonomous run
- Long-term memory to track past market regimes and prior agent conclusions
- Autonomous monitoring mode with scheduled intelligence cycles
- RAG knowledge system for strategy playbooks, historical notes, and market context retrieval
- Real-time news ingestion to enrich sentiment and event-aware reasoning

## Disclaimer

This project is for research and educational use only.  
It is not financial advice. Always do your own research before trading.
