import requests
import os
from dotenv import load_dotenv
import streamlit as st

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    """
    Fetch weather for the given city and print it nicely.
    """
    # 1. Create the API endpoint URL
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    # 2. Set query parameters
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # temperature in Celsius
    }
    
    # 3. Make the request
    response = requests.get(url, params=params)
    
    # 4. Parse JSON
    data = response.json()
    
    # 5. Extract key info
    city_name = data["name"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    
    # Return instead of print now
    return city_name, temp, humidity, description

def main():
    st.title("Welcome to the Weather App!")
    city = st.text_input("Enter the city you want the weather for:")

    if st.button("Get Weather") and city:
        city_name, temp, humidity, description = get_weather(city)

        st.subheader(f"Weather for {city_name}")

        temperature_column, humidity_column = st.columns(2)

        temperature_column.metric("Temperature", f"{temp}°C")
        humidity_column.metric("Humidity", f"{humidity}%")

        st.write(f"**Description:** {description.title()}")

if __name__ == "__main__":
    main()