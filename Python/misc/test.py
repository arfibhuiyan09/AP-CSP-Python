import requests

# 1. RECEIVE: Get live weather data from Open-Meteo API (Kissimmee, FL coordinates)
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params = {
    "latitude": 28.29,
    "longitude": -81.41,
    "current_weather": True,
    "temperature_unit": "fahrenheit",
}

weather_reply = requests.get(weather_url, params=weather_params)
weather_data = weather_reply.json()

# Pull the temperature and wind speed out of the nested dictionary
temp = weather_data["current_weather"]["temperature"]
wind = weather_data["current_weather"]["windspeed"]

# 2. SEND: Post a custom-styled embed card to Discord
webhook_url = "https://discord.com/api/webhooks/1587982409033457857/UMgknm2y_-j4ReJNvCrvzeo734CVUgl73RZ5rewgxbbvSJH_TUJm53Ys1Duh1s5QH7N3"

payload = {
    "username": "SkyWatch Weather Bot",
    "avatar_url": "https://cdn-icons-png.flaticon.com/512/1163/1163661.png",
    "embeds": [
        {
            "title": "☀️ Live Weather Report — Kissimmee, FL",
            "description": "Here is the current forecast pulled directly from Open-Meteo.",
            "color": 16753920,  # Orange sidebar color
            "fields": [
                {"name": "🌡️ Temperature", "value": f"{temp}°F", "inline": True},
                {"name": "💨 Wind Speed", "value": f"{wind} mph", "inline": True},
            ],
            "footer": {"text": "Powered by Python & Open-Meteo API"},
        }
    ],
}

discord_reply = requests.post(webhook_url, json=payload)
print("Discord Status:", discord_reply.status_code)  # 204 = Success!
