# =============================================================================
# main.py - Weather Application Entry Point
# =============================================================================

import time
import sys
from weather import WeatherFetcher, WeatherData
from history import HistoryManager
from config import API_KEY, SEPARATOR, THIN_SEPARATOR, MAX_HISTORY_DISPLAY


def print_banner():
    print("\n" + SEPARATOR)
    print("       🌤   REAL-TIME WEATHER APPLICATION   🌤")
    print("              Powered by OpenWeatherMap")
    print(SEPARATOR)


def loading_animation(message: str = "Fetching weather data", duration: float = 1.2):
    frames = ["|", "/", "-", "\\"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        print(f"\r  {frames[i % len(frames)]}  {message}...", end="", flush=True)
        time.sleep(0.1)
        i += 1
    print("\r" + " " * (len(message) + 10) + "\r", end="", flush=True)


def display_weather(data: WeatherData):
    print("\n" + SEPARATOR)
    print(f"  📍  {data.city}, {data.country}")
    print(f"  🕒  {data.report_time}")
    print(THIN_SEPARATOR)
    print(f"  🌡  Temperature   : {data.temp_celsius}°C  /  {data.temp_fahrenheit}°F")
    print(f"  🤔  Feels Like    : {data.feels_like_celsius}°C  /  {data.feels_like_fahrenheit}°F")
    print(THIN_SEPARATOR)
    print(f"  💧  Humidity      : {data.humidity}%")
    print(f"  💨  Wind Speed    : {data.wind_speed} m/s")
    print(THIN_SEPARATOR)
    print(f"  🌥  Condition     : {data.condition}")
    print(f"  📝  Description   : {data.description}")
    print(THIN_SEPARATOR)
    print(f"  🌅  Sunrise       : {data.sunrise}")
    print(f"  🌇  Sunset        : {data.sunset}")
    print(SEPARATOR)


def display_history(history: list):
    if not history:
        print("\n  ℹ  No search history yet.\n")
        return
    print(f"\n  🕘  Last {MAX_HISTORY_DISPLAY} Searched Cities:")
    print(THIN_SEPARATOR)
    for i, city in enumerate(history, start=1):
        print(f"    {i}. {city}")
    print(THIN_SEPARATOR)


def display_menu():
    print("\n  Commands:")
    print("    Enter a city name   →  Fetch weather")
    print("    history             →  View recent searches")
    print("    clear               →  Clear search history")
    print("    quit / exit / q     →  Exit the app")
    print(THIN_SEPARATOR)


class WeatherApp:
    """Main application controller."""

    def __init__(self):
        self.fetcher = WeatherFetcher(api_key=API_KEY)
        self.history_manager = HistoryManager()

    def run(self):
        print_banner()

        if API_KEY == "your_api_key_here":
            print("\n  ⚠   WARNING: API key not configured!")
            print("      Open config.py and replace 'your_api_key_here'")
            print("      with your key from https://openweathermap.org/api\n")

        display_menu()

        while True:
            try:
                user_input = input("  🔍  Enter city name: ").strip()
            except (KeyboardInterrupt, EOFError):
                self._exit()

            if not user_input:
                print("  ⚠   Please enter a city name.\n")
                continue

            command = user_input.lower()

            if command in ("quit", "exit", "q"):
                self._exit()
            elif command == "history":
                display_history(self.history_manager.get_recent(MAX_HISTORY_DISPLAY))
            elif command == "clear":
                self.history_manager.clear()
                print("  ✅  Search history cleared.\n")
            elif command == "help":
                display_menu()
            else:
                self._fetch_and_display(user_input)

    def _fetch_and_display(self, city: str):
        loading_animation(f"Fetching weather for '{city}'")
        try:
            weather = self.fetcher.fetch(city)
            display_weather(weather)
            self.history_manager.add(f"{weather.city}, {weather.country}")
        except ValueError as e:
            print(f"\n  ❌  Error: {e}\n")
        except ConnectionError as e:
            print(f"\n  🔌  Connection Error: {e}\n")
        except RuntimeError as e:
            print(f"\n  ⚠   API Error: {e}\n")
        except Exception as e:
            print(f"\n  ❗  Unexpected error: {e}\n")

    @staticmethod
    def _exit():
        print("\n  👋  Thanks for using the Weather App. Goodbye!\n")
        sys.exit(0)


if __name__ == "__main__":
    app = WeatherApp()
    app.run()