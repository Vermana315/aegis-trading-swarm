"""Simple CoinGecko API client used by the Scout agent."""

from typing import Dict, List

import requests


class CoinGeckoClient:
    """Wrapper around a subset of CoinGecko endpoints."""

    def __init__(self, base_url: str, timeout_seconds: int = 15) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds

    def search_coin(self, query: str) -> Dict:
        """Find the best coin match by user query."""
        response = requests.get(
            f"{self.base_url}/search",
            params={"query": query},
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        coins: List[Dict] = payload.get("coins", [])
        if not coins:
            raise ValueError(f"No coin found for query: {query}")
        return coins[0]

    def get_market_snapshot(self, coin_id: str) -> Dict:
        """Fetch market metrics for one coin in USD."""
        response = requests.get(
            f"{self.base_url}/coins/markets",
            params={
                "vs_currency": "usd",
                "ids": coin_id,
                "order": "market_cap_desc",
                "per_page": 1,
                "page": 1,
                "sparkline": "false",
                "price_change_percentage": "24h",
            },
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        if not payload:
            raise ValueError(f"No market data returned for coin id: {coin_id}")
        return payload[0]

    def get_trending_coin_ids(self) -> List[str]:
        """Fetch currently trending coin ids."""
        response = requests.get(
            f"{self.base_url}/search/trending",
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        coins = payload.get("coins", [])
        return [item.get("item", {}).get("id", "") for item in coins]
