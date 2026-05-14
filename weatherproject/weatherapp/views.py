from django.shortcuts import render
import requests

def home(request):
    weather = None
    error = None

    if request.method == 'POST':
        city = request.POST.get('city')
        api_key = '94816caeeb24a1e9e1c4ba847c733b54'
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

        response = requests.get(url)
        data = response.json()

        if data.get('cod') == 200:
            weather = {
                'city': data['name'],
                'temperature': round(data['main']['temp']),
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
                'date': __import__('datetime').datetime.now().strftime('%A, %d %B %Y'),
            }
        else:
            error = f"City '{city}' not found. Please try again."

    return render(request, 'weatherapp/index.html', {'weather': weather, 'error': error})