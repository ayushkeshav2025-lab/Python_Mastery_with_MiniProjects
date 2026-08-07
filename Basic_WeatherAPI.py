API_KEY = "b1fc9b556a9e23a825432491f3797357"
CITY = "Paris"
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}"
import requests

response = requests.get(URL)

weather_data = response.json()
if response.status_code == 200:
    print("API request successful!")
    print(weather_data)
else:
    print("Error occurred while fetching API data.")