from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):
    if request.method == 'POST' and 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'goa'

    PARAMS = {'units': 'metric'}
    WEATHER_API_KEY = 'f6d93e8c14f1ae8a807cad0481b9f6ac'
    GOOGLE_API_KEY = 'AIzaSyCjmFyTFTV_pzMME25gYixnZ9gqzHQpOMQ'
    SEARCH_ENGINE_ID = '2685091d8c10b4bb3'

    image_url = ''
    exception_occurred = False

    # ✅ Step 1: Fetch City Image
    try:
        search_url = (
            f"https://www.googleapis.com/customsearch/v1"
            f"?key={GOOGLE_API_KEY}"
            f"&cx={SEARCH_ENGINE_ID}"
            f"&q={city}+city"
            f"&searchType=image"
            f"&imgSize=huge"
            f"&num=1"
        )
        response = requests.get(search_url)
        data = response.json()
        print("Google Search API response:", data)

        if 'items' in data and len(data['items']) > 0:
            image_url = data['items'][0]['link']
        else:
            print("⚠️ No image results returned.")
            image_url = "https://via.placeholder.com/800x400?text=No+Image+Found"

    except Exception as e:
        print(f"❌ Error fetching image from Google API: {e}")
        image_url = "https://via.placeholder.com/800x400?text=Image+Unavailable"

    # ✅ Step 2: Fetch Weather Data
    try:
        weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        data = requests.get(weather_url, params=PARAMS).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city.title(),
            'exception_occurred': False,
            'image_url': image_url
        })

    except KeyError:
        exception_occurred = True
        messages.error(request, 'Entered city not found.')
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'Indore',
            'exception_occurred': exception_occurred,
            'image_url': image_url
        })
