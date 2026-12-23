import requests

def get_weather_description(code):

    weather_conditions = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Heavy Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Slight Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Moderate Rain Showers",
        82: "Heavy Rain Showers",
        95: "Thunderstorm"
    }

    return weather_conditions.get(code, "Unknown Weather")


def main():

    city = input("Enter city name: ")

    try:

        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if "results" not in geo_data or not geo_data["results"]:
            print("City not found!")
            return

        location = geo_data["results"][0]

        # Get weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        }

        weather_response = requests.get(
            weather_url, params=weather_params, timeout=10
        )

        weather_response.raise_for_status()

        weather_data = weather_response.json()

        current = weather_data["current"]

        # Display weather information
        print("\n========== WEATHER REPORT ==========")

        print("City:", location["name"])
        print("Country:", location["country"])

        print("Temperature:", current["temperature_2m"], "°C")

        print("Humidity:", current["relative_humidity_2m"], "%")

        print("Wind Speed:", current["wind_speed_10m"], "km/h")

        code = current["weather_code"]

        print("Weather Condition:", get_weather_description(code))

        print("====================================")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again!")

    except requests.exceptions.ConnectionError:
        print("Internet connection problem!")

    except requests.exceptions.RequestException as e:
        print("API error:", e)

    except (KeyError, IndexError, TypeError):
        print("Unexpected data received from API!")


main()
