import sys
from collections import Counter, defaultdict
from datetime import datetime
import Assistant

import requests
import json
import os

api_key = 'c76352fdece63998f9e31598bf265249'
def data_from_api(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        if requests.get(url).status_code == 200:
            response = requests.get(url).json()
            return response
        else:
            return None
    except requests.exceptions.ConnectionError:
        print("No internet connection")
    except KeyboardInterrupt:
        print("Exiting...")
        sys.exit()

def unique_data_entry(file_path, user_input):
    if os.path.exists(file_path):
        try:
            with open(file=file_path, mode="r") as file:
                data = json.load(file)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            data = []

        if user_input in data:
            pass
        else:
            data.append(user_input)
            with open(file=file_path, mode="w") as file:
                json.dump(data, file)

    else:
        print("File doesn't exist")

def retrieve_bookmarks_data(file_path):
    if os.path.exists(file_path):
        try:
            with open(file=file_path, mode="r") as file:
                data = json.load(file)
                for city in data:
                    weather_data(city=city)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            pass
    else:
        print("File doesn't exist")

def bookmarks():
    while True:
        try:
            city = input("Enter the city name to bookmarks ('B' for back): ").capitalize()
            if city == "B":
                break
            response = data_from_api(city)
            if response is None:
                print("Enter a valid city name.")
                continue
            else:
                file = "Bookmarks.json"
                unique_data_entry(file, city)
                print(f"{city} has been bookmarked.")
                break
        except KeyboardInterrupt:
            print("Exiting...")
            sys.exit()

def delete_bookmarks(file_path):
    if os.path.exists(file_path):
        try:
            with open(file_path, mode="r")as file:
                data = json.load(file)
                city = input("Enter the city name to delete: ").capitalize()
                if city in data:
                    data.remove(city)
                    with open(file=file_path, mode="w") as file:
                        json.dump(data, file)
                    print(f"Deleted {city.capitalize()} city successfully from the bookmarks.")
                else:
                    print(f"{city} was not found in your bookmarks.")
        except (FileNotFoundError, json.decoder.JSONDecodeError, KeyboardInterrupt):
            pass
    else:
        print("File doesn't exist")

def search_city():
    while True:
        try:
            city = input("Enter City ('B' for back): ").capitalize()
            if city == "B":
                break
            data = weather_data(city)
            if data is None:
                print("Enter a valid city name.")
                continue
            #working with search history
            file_path = "Search_History.json"
            unique_data_entry(file_path, city)
            break
        except KeyError:
            print("Enter the valid city name")
        except KeyboardInterrupt:
            print("Exiting...")
            sys.exit()

def weather_data(city):
    data = data_from_api(city)
    if data is None:
        return None
    else:
        print("-----------------------------------------------------------")
        print(f"                     {city.capitalize()} city")

        print(f"Country: {data['sys']['country']}")
        # print(f"Current Time: {now}")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Weather Conditions: {data['weather'][0]['main']} ({data['weather'][0]['description']})")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Wind Speed: {data['wind']['speed']} m/s")
        # print(f"Precipitation: {data['rain']['1h']}")


        return data

def search_history():
    file_path = "Search_History.json"
    with open(file=file_path, mode= 'r') as file:
        data = json.load(file)
    entry = 0
    for i in range(0, len(data)):
        if entry < 5:
            if i == len(data) - 1:
                print(data[i])
                entry += 1
            else:
                print(data[i], end=", ")
                entry += 1
        else:
            entry = 0
            print()
            if i == len(data) - 1:
                print(data[i])
                entry += 1
            else:
                print(data[i], end=", ")
                entry += 1

def clear_history():
    file_path = "Search_History.json"
    while True:
        print("1. Clear selective city")
        print("2. Clear all")
        print("3. Back")

        try:
            choice = input("Enter your choice (1-3): ")
            choice = int(choice)
        except (ValueError, KeyboardInterrupt):
            print("Enter a valid choice.")
            continue
        if choice not in (1, 2, 3):
            print("Enter a valid choice.")
            continue
        else:
            if choice == 1:
                clear_city = input("Enter city name to clear: ").capitalize()
                with open(file=file_path, mode="r") as file:
                    data = json.load(file)
                if clear_city in data:
                    data.remove(clear_city)
                    with open(file=file_path, mode="w") as file:
                        json.dump(data, file)
                    print(f"{clear_city} has been cleared successfully from the search history.")
                else:
                    print(f"{clear_city} was not found in your search history.\n")
            elif choice == 2:
                with open(file=file_path, mode='w') as file:
                    json.dump([], file)
                print("Cleared history successfully.")
                break
            elif choice == 3:
                break

def weather_forecast(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            print("\n*******************************************************************")
            print(f"                 {city} Weather Forecast")

            #find out the average
            daily_forecast = defaultdict(list)

            for forecast in data["list"]:
                date = forecast["dt_txt"].split(" ")[0]
                daily_forecast[date].append(forecast)

            for date, forecasts in daily_forecast.items():
                temp_sum = 0
                humidity_sum = 0
                pressure_sum = 0
                wind_speed_sum = 0
                high = forecasts[0]["main"]["temp"]
                low = forecasts[0]["main"]["temp_min"]
                for forecast in forecasts:
                    temp_sum += forecast["main"]["temp"]
                    humidity_sum += forecast["main"]["humidity"]
                    pressure_sum += forecast["main"]["pressure"]
                    wind_speed_sum += forecast["wind"]["speed"]
                    if high < forecast["main"]["temp_max"]:
                        high = forecast["main"]["temp_max"]
                    if low > forecast["main"]["temp_min"]:
                        low = forecast["main"]["temp_min"]

                avg_temp = temp_sum / len(forecasts)
                avg_humidity = humidity_sum / len(forecasts)
                avg_pressure = pressure_sum / len(forecasts)
                avg_wind = wind_speed_sum / len(forecasts)

                # Most frequent weather condition
                weather_list = [f["weather"][0]["description"] for f in forecasts]
                most_common_weather = Counter(weather_list).most_common(1)[0][0]

                day_name = datetime.strptime(date, "%Y-%m-%d").strftime("%A")

                print("*******************************************************************")
                print(f"Date: {date} ({day_name})")
                print(f"Weather Condition: {most_common_weather.capitalize()}")
                print(f"Average Temperature: {avg_temp:.2f}°C")
                print(f"Average High: {high:.2f}°C              Average Low: {low:.2f}°C")
                print(f"Average Humidity: {avg_humidity:.2f}%           Average Wind Speed: {avg_wind:.2f} m/s")
                print(f"Average Pressure: {avg_pressure:.2f} hPa")
                print("*******************************************************************")

            return daily_forecast


        elif response.status_code == 401:
            print("Invalid API key")
            return None
        elif response.status_code == 429:
            print("No subscription")
            return None
        else:
            print("Enter valid location")
            return None
    except TypeError:
        pass
    except requests.exceptions.ConnectionError:
        print("No internet connection")
    except KeyError:
        pass
    except IndexError:
        pass

def seven_days_forecast():
    while True:
        try:
            city = input("Enter city name to forecast ('B' for back): ").capitalize()
            if city == "B":
                break
            else:
                data = weather_forecast(city)
                if data is None:
                    continue
                else:
                    # working with search history
                    file_path = "Search_History.json"
                    unique_data_entry(file_path, city)
                    break
        except KeyboardInterrupt:
            pass


def main():
    while True:
        print("===========================================================")
        print(" 🌤️  Weather App With AI Assistant - Main Menu ")
        print("===========================================================")
        print(" 1. Enter a City Name to Search")
        print(" 2. Set Bookmarks")
        print(" 3. Show Bookmarks")
        print(" 4. Delete Bookmarks")
        print(" 5. Search History")
        print(" 6. Clear Search History")
        print(" 7. Daily Weather Forecast")
        print(" 8. Your Personal AI Assistant 🤖")
        print(" 9. Exit")
        print("===========================================================")

        input_choice = None
        try:
            input_choice = int(input("Enter a choice:  "))
            if input_choice not in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                print("Invalid choice. Please try again.")
                continue
        except KeyboardInterrupt:
            print("\nThank you for using Weather Forecast App")
            exit()
        except ValueError:
            print("Please enter a valid choice.")
            continue

        match input_choice:
            case 1:
                search_city()
                print('............................................')
            case 2:
                bookmarks()
                print('............................................')
            case 3:
                print("===========================================================")
                print("...................... Your Bookmarks .....................")
                print("===========================================================")
                retrieve_bookmarks_data("Bookmarks.json")
                print("===========================================================")
            case 4:
                delete_bookmarks("Bookmarks.json")
                print("===========================================================")
            case 5:
                print("===========================================================")
                print("...................... Search History ......................")
                print("===========================================================")
                search_history()
                print("===========================================================")
            case 6:
                print("===========================================================")
                print("...................... Clear History ......................")
                print("===========================================================")
                clear_history()
                print("===========================================================")
            case 7:
                print("===========================================================")
                print("............... Seven days weather forecast ...............")
                print("===========================================================")
                seven_days_forecast()
                print("===========================================================")
            case 8:
                Assistant.main()
                print("Thank you for using Ai Assistant")
                print("...................................................................")
            case 9:
                exit()

if __name__ == "__main__":
    print("..............Welcome to Weather Forecast App..............")
    main()