from flask import Flask, render_template, request
import requests
from config import API_KEY  # Import API key from config file
app = Flask(__name__)

# Replace with your AccuWeather API key

def get_location_key(city):
    """Get the location key for a city"""
    url = 'https://dataservice.accuweather.com/locations/v1/cities/search'
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    params = {
        'q': city
    }
    
    try:
        print(f"Searching for city: {city}")
        response = requests.get(url, params=params, headers=headers)
        
        print(f"Status code: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        
        if response.status_code != 200:
            print(f"Error: API returned status code {response.status_code}")
            return None
            
        data = response.json()
        print(f"Number of results: {len(data) if data else 0}")
        
        if data and len(data) > 0:
            location_key = data[0]['Key']
            print(f"Location key found: {location_key}")
            return location_key
        else:
            print("No location found")
            return None
            
    except Exception as e:
        print(f"Error: {e}")
        return None

def get_weather(location_key):
    """Get current weather conditions"""
    url = f'https://dataservice.accuweather.com/currentconditions/v1/{location_key}'
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    
    try:
        print(f"Getting weather for location key: {location_key}")
        response = requests.get(url, headers=headers)
        
        print(f"Weather Status code: {response.status_code}")
        print(f"Weather Response: {response.text[:500]}")
        
        if response.status_code != 200:
            print(f"Error getting weather")
            return None
            
        data = response.json()
        
        if data and len(data) > 0:
            return data[0]
        return None
        
    except Exception as e:
        print(f"Error: {e}")
        return None

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    error = None
    city = None
    
    if request.method == 'POST':
        city = request.form.get('city')
        
        if city:
            location_key = get_location_key(city)
            
            if location_key:
                weather_data = get_weather(location_key)
                if not weather_data:
                    error = 'Could not get weather data. Check terminal for details.'
            else:
                error = 'City not found or API error. Check terminal for details.'
    
    return render_template('index.html', weather=weather_data, city=city, error=error)

if __name__ == '__main__':
    app.run(debug=True)
