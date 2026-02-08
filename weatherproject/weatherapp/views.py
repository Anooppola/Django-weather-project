from django.shortcuts import render
import requests
import datetime
from django.contrib import messages #Allows showing error/success messages in templates.

def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'indore'

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=ea8939c5ae8828df8909a925a0415686'
    params = {'units': 'metric'} # Tells API to return °C instead of Kelvin.

    API_KEY = 'AIzaSyBSdd0VXkmRkqpC9H_wc9JTyoDqlJSyWFo'
    SEARCH_ENGINE_ID = '96fab31ea9e5641ac'
    
    default_bg = 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600'
    
    try:
        # ========= WEATHER API =========
        weather_data = requests.get(url, params=params).json()
        
        description = weather_data['weather'][0]['description']
        icon = weather_data['weather'][0]['icon']
        temp = weather_data['main']['temp']

        # ========= GOOGLE IMAGE SEARCH =========
        query = f"{city} city skyline"
        start = 1

        city_url = (
            f"https://www.googleapis.com/customsearch/v1"
            f"?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}"
            f"&searchType=image&imgSize=large&start={start}"
        )

        image_response = requests.get(city_url).json()
        search_items = image_response.get("items")

        # If Google returns at least one image:
        if search_items and len(search_items) > 0:
            image_url = search_items[0].get("link")

        # ------------ FALLBACK (IMPORTANT) ------------
        # If Google gives no results or invalid URL
        if not image_url:
            image_url = f"https://source.unsplash.com/1600x900/?{city},city"

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': f"http://openweathermap.org/img/w/{icon}.png",
            'temp': temp,
            'day': datetime.date.today(),
            'city': city,
            'exception_occured': False,
            'image_url': image_url
        })

    except Exception as e:
        messages.error(request, 'entered data is not available to API')

        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': datetime.date.today(),
            'city': 'indore',
            'exception_occured': True,

            # Fallback background in error case also
            'image_url': "https://source.unsplash.com/1600x900/?nature"
        })



