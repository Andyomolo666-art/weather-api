import requests

api_key = "be5a808706ffdf6a12ce40a7b6115788"
api_url = "https://api.openweathermap.org/data/2.5/weather"

city = input("Write your city:")

response = requests.get(
    url=api_url,
    params={
        "q": "Nairobi",
        "appid": api_key,
        "units": "metric"
    }
)

weather_data = response.json()
print(city, "temperature is", weather_data['main']['temp'])
