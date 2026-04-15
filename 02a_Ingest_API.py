import requests
import pandas as pd

# step 1: Define coordinates (example: Miami, FL)
latitude = 25.7617
longitude = -80.1918

# Step 2: Construct the Open-Meteo API URL
url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true'
print(url)

# Step 3: make a get request to API
response = requests.get(url)

# Step 4: Check if the request was successful and parse the data
if response.status_code == 200:
    data = response.json()
    #print(data)

    # Step 5: Extract the 'current_weather' section
    weather_data = {
        'Latitude': latitude,
        'Longitude': longitude,
        'Temperature (C)': data['current_weather']['temperature'],
        'Wind Speed (km/h)': data['current_weather']['windspeed'],
        'Wind Direction (degree)': data['current_weather']['winddirection'],
        'Weather code': data['current_weather']['weathercode'],
        'Time': data['current_weather']['time']
    }

    # Step 6: Convert the data into a Data Frame
    df_weather = pd.DataFrame([weather_data])

    #Step 7: Display the Data Frame
    print(df_weather)

else:
    print(f"Failed to fetch weather data. Status code: {response.status_code}")