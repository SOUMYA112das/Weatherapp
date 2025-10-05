import requests
import os
api_key = "c9096cf6499a718f7e9ee9687271b2ff"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city: str , units: str = "metric"):
    if not api_key:
        raise RuntimeError("Openweathermap API KEY not found. Set OWN_API_KEY enviroment variable or hardcore it.")
    


    params = {
        "q": city,
        "appid": api_key,
        "units": units
    }


    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data : {e}")
        return None
    






def display_weather(weather_data):
    if weather_data:
        city_name = weather_data["name"]
        temperature = weather_data["main"] ["temp"]
        feels_like = weather_data ["main"] ["feels_like"]
        description = weather_data ["weather"] [0] ["description"]
        humidity = weather_data ["main"] ["humidity"]


        print(f"Weather in {city_name}")
        print(f"Temperature: {temperature} °C (feels like {feels_like}°C)")
        print(f"Description: {description.capitalize()}")
        print(f"Humidity: {humidity}%")

    else:
        print(f"Could not retrieve weather information.")




if __name__ == "__main__":
    city_input = input(f"Enter a city name: ")
    weather_info = get_weather(city_input)
    display_weather(weather_info)      