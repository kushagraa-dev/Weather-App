# =============================================================================
# weather.py - Weather Data Fetching and Processing Logic
# =============================================================================

import requests
from datetime import datetime, timezone, timedelta
from config import API_KEY, BASE_URL, REQUEST_TIMEOUT


class WeatherData:
    """Data class that holds all parsed weather information for a city."""

    def __init__(self, raw: dict):
        # --- Location ---
        self.city = raw.get("name", "N/A")
        self.country = raw.get("sys", {}).get("country", "N/A")

        # --- Temperature (API returns Kelvin) ---
        main = raw.get("main", {})
        self.temp_kelvin = main.get("temp", 273.15)
        self.feels_like_kelvin = main.get("feels_like", 273.15)
        self.temp_celsius = round(self.temp_kelvin - 273.15, 1)
        self.feels_like_celsius = round(self.feels_like_kelvin - 273.15, 1)
        self.temp_fahrenheit = round((self.temp_celsius * 9 / 5) + 32, 1)
        self.feels_like_fahrenheit = round((self.feels_like_celsius * 9 / 5) + 32, 1)

        # --- Humidity ---
        self.humidity = main.get("humidity", 0)

        # --- Wind ---
        self.wind_speed = raw.get("wind", {}).get("speed", 0)

        # --- Weather Condition ---
        weather_list = raw.get("weather", [{}])
        self.condition = weather_list[0].get("main", "N/A")
        self.description = weather_list[0].get("description", "N/A").capitalize()

        # --- Sunrise / Sunset in city's local time ---
        sys_data = raw.get("sys", {})
        timezone_offset = raw.get("timezone", 0)
        city_tz = timezone(timedelta(seconds=timezone_offset))
        self.sunrise = datetime.fromtimestamp(sys_data.get("sunrise", 0), tz=city_tz).strftime("%I:%M %p")
        self.sunset = datetime.fromtimestamp(sys_data.get("sunset", 0), tz=city_tz).strftime("%I:%M %p")

        # --- Report Timestamp ---
        self.report_time = datetime.now().strftime("%A, %d %B %Y  |  %I:%M:%S %p")


class WeatherFetcher:
    """Responsible for communicating with the OpenWeatherMap API."""

    def __init__(self, api_key: str = API_KEY, base_url: str = BASE_URL):
        self.api_key = api_key
        self.base_url = base_url

    def fetch(self, city: str) -> WeatherData:
        """Fetch weather data for the given city."""
        params = {"q": city, "appid": self.api_key}

        try:
            response = requests.get(self.base_url, params=params, timeout=REQUEST_TIMEOUT)

            if response.status_code == 404:
                raise ValueError(f"City '{city}' not found. Please check the spelling and try again.")
            elif response.status_code == 401:
                raise ValueError("Invalid API key. Please check your API key in config.py.")
            elif response.status_code == 429:
                raise RuntimeError("Too many requests. You have exceeded your API call limit.")
            elif response.status_code != 200:
                raise RuntimeError(f"Unexpected API response: HTTP {response.status_code}.")

            return WeatherData(response.json())

        except requests.exceptions.ConnectionError:
            raise ConnectionError("No internet connection. Please check your network and try again.")
        except requests.exceptions.Timeout:
            raise ConnectionError(f"Request timed out after {REQUEST_TIMEOUT}s. Please try again.")
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Network error occurred: {e}")