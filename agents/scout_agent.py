"""Scout Agent: fetches market intelligence from CoinGecko."""

from datetime import datetime, timezone

from utils.coingecko_client import CoinGeckoClient
from utils.logger import ExecutionLogger
from utils.models import MarketSnapshot


class ScoutAgent:
    """Agent responsible for collecting real-time market data."""

    def __init__(self, client: CoinGeckoClient, logger: ExecutionLogger) -> None:
        self.client = client
        self.logger = logger

    def run(self, coin_query: str) -> MarketSnapshot:
        """Fetch and normalize market data for the requested coin."""
        self.logger.log("Scout Agent", "Gathering market intelligence...")
        self.logger.log("Scout Agent", f"Scanning CoinGecko for target asset '{coin_query}'.")
        coin = self.client.search_coin(coin_query)

        coin_id = coin.get("id", "")
        self.logger.log("Scout Agent", f"Resolved coin id: {coin_id}.")

        market_data = self.client.get_market_snapshot(coin_id)
        trending_coin_ids = self.client.get_trending_coin_ids()
        is_trending = coin_id in trending_coin_ids

        snapshot = MarketSnapshot(
            coin_id=coin_id,
            coin_symbol=market_data.get("symbol", coin.get("symbol", "")).lower(),
            coin_name=market_data.get("name", coin.get("name", coin_query)),
            current_price_usd=float(market_data.get("current_price", 0.0)),
            change_24h_percent=float(market_data.get("price_change_percentage_24h", 0.0)),
            volume_24h_usd=float(market_data.get("total_volume", 0.0)),
            market_cap_usd=float(market_data.get("market_cap", 0.0)),
            is_trending=is_trending,
            fetched_at_utc=datetime.now(timezone.utc),
        )

        self.logger.log("Scout Agent", "Market snapshot assembled successfully.")
        return snapshot
