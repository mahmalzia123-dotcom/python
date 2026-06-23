import requests
import json

city = input("KINDLY ENTER YOUR RESPECTIVE CITY NAME: ")
api_key = "5ab5e8355c47ff0a1018c66243effdc9"

api_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(api_url)
data=response.json()
print(data)
temp = data["main"]["temp"]
weather = data["weather"][0]["description"]

print("Temperature:", temp)
print("Weather:", weather)
