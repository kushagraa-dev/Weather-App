# =============================================================================
# config.py - Configuration Settings for Weather Application
# =============================================================================

# Get your free API key from: https://openweathermap.org/api
API_KEY = "your_api_key_here"

# Base URL for OpenWeatherMap's current weather endpoint
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Request timeout in seconds
REQUEST_TIMEOUT = 10

# File to persist search history between sessions
HISTORY_FILE = "search_history.txt"

# Maximum number of recent cities to display
MAX_HISTORY_DISPLAY = 5

# Maximum number of history entries to keep in the file
MAX_HISTORY_ENTRIES = 100

# Separator lines used in formatted output
SEPARATOR = "=" * 55
THIN_SEPARATOR = "-" * 55