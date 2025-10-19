import urllib.request
import json

# Define the API endpoint and parameters
base_url = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/"
location = "Gdansk"
api_key = "5KF6VFNG3W6XTUJTMPMQ7PAL6"
unit_group = "metric"
content_type = "json"

# Construct the full API request URL
request_url = f"{base_url}{location}?unitGroup={unit_group}&contentType={content_type}&key={api_key}"

try:
    # Make the request to the API
    with urllib.request.urlopen(request_url) as response:
        if response.status == 200:
            # Read and decode the response
            data = response.read().decode()
            
            # Parse the JSON data
            weather_data = json.loads(data)
            
            # Example of accessing data: print the first day's temperature forecast
            first_day = weather_data['days'][1]
            print(f"Date: {first_day['datetime']}, Temperature: {first_day['tempmax']}°C")
        else:
            print(f"Error: Received response code {response.status}")
except urllib.error.URLError as e:
    print(f"Error: {e.reason}")