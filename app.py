from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "ede3e36b0379fe1bcaa0a6c861967a6f"  # вставь свой ключ


def get_weather(city_name: str, api_key: str):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city_name}&appid={api_key}&units=metric&lang=ru"
    )
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    return {
        "city": data["name"],
        "temp": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "description": data["weather"][0]["description"].capitalize(),
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "icon": data["weather"][0]["icon"]  # ← иконка погоды
    }


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")

        if not city:
            error = "Введите название города!"
        else:
            weather = get_weather(city, API_KEY)
            if weather is None:
                error = "Не удалось получить данные. Проверьте город или API-ключ."

    return render_template("index.html", weather=weather, error=error)


if __name__ == "__main__":
    app.run(debug=True)
