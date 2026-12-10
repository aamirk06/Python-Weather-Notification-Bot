# 🌦️ Weather Notification Bot using Python & Telegram

## 📌 Project Overview

The Weather Notification Bot is a Python-based application that fetches weather forecast data from the **OpenWeather API** and sends weather notifications directly to a user's **Telegram account**.

The application checks upcoming weather conditions and notifies users if rain or other precipitation is expected, helping them decide whether to carry an umbrella.

## 🚀 Features

- Fetches weather forecast data using the OpenWeather API.
- Uses latitude and longitude to identify a location.
- Checks upcoming weather conditions.
- Detects rain and other precipitation-related conditions.
- Sends automated weather notifications through Telegram.
- Uses Python Requests to communicate with external APIs.
- Supports location-based weather forecasting.

## 🛠️ Technologies Used

- **Python 3**
- **Requests** – For making HTTP requests.
- **OpenWeather API** – For retrieving weather forecast information.
- **Telegram Bot API** – For sending notifications.
- **JSON** – For handling API responses.

## 📂 Project Structure

```text
Weather-Notification-Bot/
│
├── weather_bot.py       # Main Python application
├── .env                 # API credentials (not uploaded)
├── .gitignore           # Files excluded from Git
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Weather-Notification-Bot
```

### 3. Install Required Libraries

```bash
pip install requests python-dotenv
```

### 4. Configure API Credentials

Create an account on OpenWeather and generate an API key.

Create a Telegram bot using [BotFather](https://t.me/BotFather) and obtain your bot token.

Get your Telegram Chat ID using the Telegram Bot API.

Create a `.env` file in your project directory:

```env
OPENWEATHER_API_KEY=your_openweather_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_telegram_chat_id
```

**Important:** Never upload your API keys or Telegram bot token to GitHub.

### 5. Run the Application

```bash
python weather_bot.py
```

## 🌍 Weather Configuration

The application uses latitude and longitude to fetch weather forecasts.

Example: Kanpur, Uttar Pradesh, India.

```python
parameters = {
    "lat": 26.4499,
    "lon": 80.3319,
    "appid": open_weather_api,
    "cnt": 4,
    "units": "metric"
}
```

The `cnt` parameter specifies the number of forecast entries to retrieve.

## 🔄 How It Works

1. The Python application sends a request to the OpenWeather API.
2. The API returns weather forecast information in JSON format.
3. Python extracts the weather condition codes.
4. The application checks whether precipitation-related conditions are present.
5. Based on the forecast, it generates a notification.
6. The Telegram Bot API sends the notification to the user's Telegram chat.

## 📩 Sample Notifications

**When precipitation is expected:**

```text
Bring an umbrella! Rain or other precipitation may occur.
```

**When precipitation is not expected:**

```text
I don't think an umbrella is necessary.
```

## 🔐 Security

- Store API credentials in environment variables.
- Add `.env` to `.gitignore`.
- Never commit private API keys or Telegram bot tokens.
- Regenerate credentials immediately if they are accidentally exposed.

## 🔮 Future Improvements

- Support multiple cities.
- Add daily weather summaries.
- Schedule automatic notifications.
- Include temperature, humidity, and wind speed.
- Add severe weather alerts.
- Allow users to select their preferred location.

## 👨‍💻 Author

**Aamir Khan**

B.Tech | Computer Science and Engineering

Interested in Python Development, APIs, Data Analytics, and Backend Development.

## 📜 License

This project is open-source and available for educational and learning purposes under the MIT License.
