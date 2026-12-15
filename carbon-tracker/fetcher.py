import requests

BASE_URL = "https://api.carbonintensity.org.uk"


class CarbonFetcher:
    def __init__(self, timeout=10):
        self.timeout = timeout

    def _get(self, path):
        """Call the API and return the parsed JSON, or None if it fails."""
        try:
            response = requests.get(BASE_URL + path, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as error:
            print(f"API request failed: {error}")
            return None

    def get_current(self):
        """Return the current half-hour reading as a dict."""
        data = self._get("/intensity")
        if data is None:
            return None
        return data["data"][0]

    def get_today(self):
        """Return a list of today's half-hour readings."""
        data = self._get("/intensity/date")
        if data is None:
            return []
        return data["data"]


if __name__ == "__main__":
    fetcher = CarbonFetcher()
    print(fetcher.get_current())
    print(len(fetcher.get_today()), "readings today")