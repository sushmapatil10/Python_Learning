
import requests   # request library used to send http request and interact with web servers. 
                  # send request using various method like GET, POST ,PUT, DELETE

def get_weather(api_key,city):
    base_url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric" 
    response=requests.get(base_url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching weather data. Status Code: {response.status_code}")
        return None
    
    
def display_Weather(weather_data):
    print(f"Weather in {weather_data  ['name']}:") 
    print(f"Temrature:{weather_data['main']['temp']}0C")
    print(f"Humidity:{weather_data['main']['humidity']}%")
    print(f"Weather Condition:{weather_data['weather'][0]['description']}")

def main():
    api_key="4307913281a6b9e8900dcd3e272a8a4d"
    city=input("Enter city name:")
    weather_data = get_weather(api_key, city)
    if weather_data: 
       display_Weather(weather_data)    

if __name__ == "__main__":
    main()