from django.shortcuts import render
import requests
from datetime import datetime

# Create your views here.
def home(request):
    API_KEY = "824518eebdfccea2155ac068b49fd868"
    city = request.GET.get("city","Delhi")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
     context = {
        "error": "Please enter a valid city name."
    }
     return render(request, "home.html", context) 

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]
    cloud = data["weather"][0]["description"]
    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
    sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")
    city_name = data["name"]
    context = {
        "temperature": temperature,
        "wind": wind,
        "cloud": cloud,
        "humidity": humidity,
        "sunrise": sunrise,
        "sunset": sunset,
        "city_name" : city_name,
    }
    return render(request ,'home.html',context)