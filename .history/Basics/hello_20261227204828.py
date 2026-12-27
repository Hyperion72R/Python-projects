# Comments

""" 
Package test

import requests

response = requests.get("https://api.github.com")
print(response.status_code)

200 is OK, 404 is Not Found

"""
# Single-line comments
# VS
# Multi-line comments

import request
from datetime import datetime, timedelta
import datetime
from dotenv import load_dotenv
import statistics
import platform
import os
import json
import random
from math import sqrt, pi
import math
test1 = (
    "TEST 1"
    "TEST 2"
)

test2 = """
TEST 1
TEST 2
"""

# full name with underscore

long_dash = "-"

first_name = "John"
last_name = "Krak"

full_name = first_name + " " + last_name

dash_quantity = len(full_name)

underscore = long_dash * dash_quantity

full_name_plus_underscore = full_name + '\n'+underscore

print(full_name_plus_underscore)

# booleans

Test = True

Test2 = False

X = Test or Test2

# string manipulation

name = "John"

string = f"Hi there, my name is {name}"

string.title()

# if statements

temperature_check = False

temperature = 11

""" 
if temperature > 25:
    print("It's very hot!")
elif temperature > 25:
    print("It's hot!")
else:
    print("It's nice weather!")
"""

if temperature_check:
    if temperature >= 25:
        print("enjoy the weather!")
    else:
        print("need to wait")
else:
    print("the thermometer doesn't work")


# loops

for i in range(5):
    print(i, "test")


# Data structures

# list

age = 25

has_licence = False

my_list = ["Alice", 25, age, True, has_licence]

name = my_list[0]

has_license = my_list[-1]

my_list[0] = "Anna"


my_list.append("Alice")

my_list.insert(1, "Alice")

my_list.remove(25)


# dictionaries

person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}


person["age"] = 30


# tuples

empty = ()

point = (3, 5)

colors = ("red", "blue", "green")

print(point[0])


# sets


empty_set = set()

number = {1, 2, 3}

fruits = set(["apple", "orange", "plum"])


scores = [1, 2, 3, 4, 5, 6, 7, 7, 7]

uniqe_scores = set(scores)


# Functions

def greet():
    print("Hello!")


greet()


def calculate_total():
    pass


calculate_total()


def check_weather(temperature):
    if temperature > 25:
        print("It's hot!")
    else:
        print("It's nice weather!")


check_weather(27)


def greet(name):
    print(f"Hello, {name}")


greet("Alice")

greet(name="Anna")

# name = n
# lastName = ln
# l = location


def greet2(n, ln="Kama", l="Madera"):
    print(f"Hello, {n} {ln} from {l}")


# greet2()
# reverse order

greet2(ln="Nana", n="Nadia")


# calculator


# Global variable vs local variable
# difference in discount variable

# global variable
discount = 20


def calculate_total(price, tax_rate, discount):
    tax_rate = 0.08
    # local variable
    discount = 10

    tax = price * tax_rate
    final_price = price + tax - discount
    # return round(final_price, 2)

    print(f"Total: ${final_price}")


discount

total = calculate_total(price=100, tax_rate=0.08, discount=10)


# return value from function

def add_print(a, b):
    print(a+b)


add_print(a=5, b=10)


def add_return(a, b, c):
    return a + b + c


result = add_return(a=5, b=10, c=10)

result + 20


def calculate_area(width, height):
    area = width * height

    return area


room_area = calculate_area(10, 12)

print(f"Room size: {room_area} sq ft")

print("interactive session vs terminal")


# add_print is visible in the terminal
def add_print(a, b):
    print(a+b)


print_result = add_print(a=5, b=10)
#  variable print_result is not visible in interactive session


# add_return is not visible in the terminal
def add_return(a, b):
    return a+b


result = add_return(a=5, b=10)
# variable result is visible in interactive session


# Using return values


def double(number):
    return number * 2


# Store in variable
result = double(5)

# Use in expressions
total = double(5) + double(3)

# pass to other functions
print(double(10))

# Use in conditions
if double(7) > 10:
    print("Big number")


def simple_function():
    numbers = [1, 2, 3, 4, 5, 6, 7]
    first_number = numbers[0]
    last_number = numbers[-1]
    return first_number, last_number

# f = first_number
# l = last_number


f, l = simple_function()

# print vs return


def get_greeting_print(name):
    print(f"Hello {name}!")
# Just displays


def get_greeting_return(name):
    return (f"Hello {name}!")


get_greeting_print("Anna")

get_greeting_return("Lola")

# add math module

math.sqrt(16)


sqrt(16)

# import math

# import random

# from math import sqrt

sqrt16 = sqrt(16)

number = random.randint(1, 10)

choice = random.choice(["apple", "bannana", "orange"])

# import datetime

today = datetime.date.today()

# time in Japan

# from datetime import datetime, timedelta


def godzina_w_japonii():
    utc_time = datetime.utcnow()
    tokyo_time = utc_time + timedelta(hours=9)
    return tokyo_time.strftime("%Y-%m-%d %H:%M:%S")


print("Aktualna godzina w Japonii:", godzina_w_japonii())

# JSON
# import json
person_date = {"name": "Anna", "age": 30}
json_string = json.dumps(person_date)


# OS

# import os

# prints the current working directory
# and lists all files and folders inside it.

current_dir = os.getcwd()
print(f"Current directory: {current_dir}")

files = os.listdir(current_dir)
print("Files in directory:")
for f in files:
    print(f" - {f}")


# List files in a directory

# def list_files(path="."):
#     return os.listdir(path)

# import os


def list_files(path=".", count=True):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Path '{path}' does not exist")

    files = sorted(os.listdir(path))

# optional count parameter
    if count:
        return files, len(files)

    return files


# example
print(list_files())


# Check if a file exists

# import os

# Add try/except to handle OSError

def file_exists(filename):
    try:
        if os.path.isfile(filename):
            size = os.path.getsize(filename)
            return f"File exists. Size: {size} bytes"
        else:
            return "File does not exist"
    except OSError:
        return "Error accessing file"


print(file_exists("test.txt"))

# import os

# Checks if the given file exists.
# If it exists, returns its size in bytes.
# If it does not exist, returns an error message.


def file_size_check(name):
    if not os.path.isfile(name):
        return "File does not exist"
    size = os.path.getsize(name)
    return f"File size: {size} bytes"


print(file_size_check("test"))


# Returns basic operating system information (name, system, and release).
# If os.name is "nt", it replaces it with a more descriptive Windows name.
# When run directly, the script prints this information.

def system_name():
    """
    Returns basic information about the operating system.
    """
    os_name = os.name
    if os_name == "nt":
        os_name = "windows new technology"

    return {
        "os_name": os_name,
        "system": platform.system(),
        "release": platform.release()
    }


if __name__ == "__main__":
    info = system_name()
    print("Operating system info:")
    for key, value in info.items():
        print(f"{key}: {value}")


# Simple statistics function (statistics module)

# Calculates basic statistics (count, mean, median, min, max, std deviation)
# for a given list of numbers and returns them as a dictionary.


# import statistics


def basic_statistics(numbers):
    """
    Returns basic statistics for a list of numbers.
    """
    if not numbers:
        return "List is empty"

    try:
        mode_value = statistics.mode(numbers)
    except statistics.StatisticsError:
        mode_value = "No unique mode"

    return {
        "count": len(numbers),
        "mean": round(statistics.mean(numbers), 2),
        "median": statistics.median(numbers),
        "mode": mode_value,
        "min": min(numbers),
        "max": max(numbers),
        "std_dev": round(statistics.stdev(numbers), 2) if len(numbers) > 1 else 0
    }


# example
data = [117, 234, 532, 643, 436]

result = basic_statistics(data)

print("Statistics:")
for key, value in result.items():
    print(f"{key}: {value}")


# Prime number func

def is_prime(number=None):
    # If no number is provided, return a friendly message
    if number is None:
        return "Please provide a number to check."

    try:
        number = int(number)  # try to convert to integer
    except ValueError:
        return "Please enter a valid integer."

    if number < 2:
        return False  # Numbers less than 2 are not prime

    # Iterate from 2 up to the square root of the number (inclusive).
    # If the number has any divisor in this range, it is not prime.
    # We only check up to sqrt(number) because any larger factor
    # would have a corresponding smaller factor already checked.
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:   # Check if 'number' is divisible by i
            return False

    return True  # If no divisors were found, the number is prime


# Usage examples:
print(is_prime(7))      # True
print(is_prime())   # True
print(is_prime("a"))    # "Please enter a valid integer."


# Anomaly Detector
def find_anomalies(data):
    # Calculates the mean and standard deviation of the data,
    # then returns values that deviate from the mean by more than 2 standard deviations (anomalies).
    mean = sum(data) / len(data)
    std_dev = (sum((x - mean) ** 2 for x in data) / len(data)) ** 0.5
    anomalies = [x for x in data if abs(x - mean) > 2 * std_dev]
    return anomalies


# Example usage
dataset = [10, 12, 11, 13, 200, 12, 11]
print("Anomalies:", find_anomalies(dataset))


# weather API

# Coordinates to get weather data
latitude = 48.86   # Paris latitude
longitude = 2.36   # Paris longitude

# API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Create the request
response = requests.get(url)
data = response.json()

print(data)

type(data)

data.keys()

temperature = data["current"]["temperature_2m"]

print(f"Temperature in Paris: {temperature}°C")


def get_weather(latitude, longitude):
    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']


# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")

# Comparison of temperatures

temps = {}

cities = {
    "Paris": (48.85, 2.35),
    "London": (51.50, -0.12),
    "Tokyo": (35.68, 139.69)
}

# Loop through each city, fetch its temperature, store results,
# then find and print the city with the highest temperature

for name, (lat, lon) in cities.items():
    temps[name] = get_weather(lat, lon)

warmest = max(temps, key=temps.get)

print(f"Warmest city: {warmest} ({temps[warmest]}°C)")

#  temperature difference


def temperature_difference_details(temps_dict):

    # Finds the warmest and coldest entries in the dictionary
    # and returns their names along with the temperature difference.

    warmest = max(temps_dict, key=temps_dict.get)
    coldest = min(temps_dict, key=temps_dict.get)

    diff = temps_dict[warmest] - temps_dict[coldest]
    diff = round(diff, 1)

    return warmest, coldest, diff


warmest, coldest, diff = temperature_difference_details(temps)

print(f"Warmest: {warmest} ({temps[warmest]}°C)")
print(f"Coldest: {coldest} ({temps[coldest]}°C)")
print(f"Difference: {diff}°C")

# __________________________

# Weather for Warsaw => OLD VESION

# Coordinates to get weather data

# warsaw_latitude = 52.17   # Warsaw latitude
# warsaw_longitude = 20.99   # Warsaw longitude


# API URL with our parameters
# url_2 = f"https://api.open-meteo.com/v1/forecast?latitude={warsaw_latitude}&longitude={warsaw_longitude}&current=temperature_2m"

# import requests


# Create the request
# response_2 = requests.get(url_2)
# data_2 = response_2.json()

# print(data_2)

# type(data_2)

# data_2.keys()

# temperature = data_2["current"]["temperature_2m"]

# print(f"Temperature in Warsaw: {temperature}°C")


# def get_weather_2(warsaw_latitude, warsaw_longitude):
#     response_2 = requests.get(
#         f"https://api.open-meteo.com/v1/forecast?latitude={warsaw_latitude}&longitude={warsaw_longitude}&current=temperature_2m,wind_speed_10m")
#     data_2 = response_2.json()
#     return data_2['current']['temperature_2m']


# Get temperature for different cities in Poland

# Warsaw_temp = get_weather_2(52.17, 20.99)

# Gizycko_temp = get_weather_2(54.04, 21.77)

# Zabrze_temp = get_weather_2(50.31, 18.78)

# # Get temperature unit from API

# temperature_unit = data_2["current_units"]["temperature_2m"]

# print(f"Temperature in Warsaw: {temperature}{temperature_unit}")


# Comparison of temperatures between cities

# temps_2 = {}

# cities_2 = {
#     "Warsaw": (52.17, 20.99),
#     "Gizycko": (54.04, 21.77),
#     "Zabrze": (50.31, 18.78)
# }

# Find and print the city with the highest temperature in Poland from variable cities_2

# for name_2, (lat_2, lon_2) in cities_2.items():
#     temps_2[name_2] = get_weather_2(lat_2, lon_2)

# warmest_2 = max(temps_2, key=temps_2.get)

# print(f"Warmest city: {warmest_2} ({temps_2[warmest_2]}°C)")


#  temperature difference


# def temperature_difference_details_2(temps_dict_2):

#     # Finds the warmest and coldest entries in the dictionary
#     # and returns their names along with the temperature difference.

#     warmest_2 = max(temps_dict_2, key=temps_dict_2.get)
#     coldest_2 = min(temps_dict_2, key=temps_dict_2.get)

#     diff_2 = temps_dict_2[warmest_2] - temps_dict_2[coldest_2]
#     diff_2 = round(diff_2, 1)

#     return warmest_2, coldest_2, diff_2


# warmest_2, coldest_2, diff_2 = temperature_difference_details_2(temps_2)

# print(f"Warmest: {warmest_2} ({temps_2[warmest_2]}°C)")
# print(f"Coldest: {coldest_2} ({temps_2[coldest_2]}°C)")
# print(f"Difference: {diff_2}°C")

# # Describe weather based on temperature


# def weather_description(temp):
#     if temp < 0:
#         return "very cold"
#     elif temp < 10:
#         return "cold"
#     elif temp < 20:
#         return "mild"
#     elif temp < 30:
#         return "warm"
#     else:
#         return "hot"


# print(f"Warsaw is {weather_description(Warsaw_temp)}")
# print(f"Gizycko is {weather_description(Gizycko_temp)}")
# print(f"Zabrze is {weather_description(Zabrze_temp)}")


# Get current temperature, wind speed and weather code from Open-Meteo API

# def get_weather_details(lat, lon):
#     response = requests.get(
#         f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m,weather_code"
#     )
#     data = response.json()

#     return {
#         "temp": data["current"]["temperature_2m"],
#         "wind": data["current"]["wind_speed_10m"],
#         "code": data["current"]["weather_code"]
#     }


# warsaw = get_weather_details(*cities_2["Warsaw"])

# print(f"Warsaw: {warsaw['temp']}°C")
# print(f"Wind: {warsaw['wind']} km/h")


# def wind_description(wind):
#     if wind < 10:
#         return "light wind"
#     elif wind < 25:
#         return "moderate wind"
#     else:
#         return "strong wind"


# print(f"Wind conditions: {wind_description(warsaw['wind'])}")

# _______________________________________________________________________________

# import requests X

# __________________________
# Weather for cities (Open-Meteo) - Improved version


def get_weather_details_2(lat_2, lon_2):
    # Fetch weather data from Open-Meteo API using latitude and longitude
    response_2 = requests.get(
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat_2}&longitude={lon_2}"
        "&current=temperature_2m,wind_speed_10m,weather_code,precipitation"
    )
    data_2 = response_2.json()
# Extract and return selected current weather metrics
    return {
        "temp_2": data_2["current"]["temperature_2m"],
        "wind_2": data_2["current"]["wind_speed_10m"],
        "code_2": data_2["current"]["weather_code"],
        "rain_2": data_2["current"]["precipitation"]
    }


def weather_description_2(temp_2):
    if temp_2 < 0:
        return "very cold"
    elif temp_2 < 10:
        return "cold"
    elif temp_2 < 20:
        return "mild"
    elif temp_2 < 30:
        return "warm"
    else:
        return "hot"


def wind_description_2(wind_2):
    if wind_2 < 10:
        return "light wind"
    elif wind_2 < 25:
        return "moderate wind"
    else:
        return "strong wind"


cities_2 = {
    "Warsaw": (52.17, 20.99),
    "Gizycko": (54.04, 21.77),
    "Zabrze": (50.31, 18.78),
}

weather_2 = {}

# Fetch data

for city_2, (lat_2, lon_2) in cities_2.items():
    weather_2[city_2] = get_weather_details_2(lat_2, lon_2)

# __________________________
# Print results for each city

warsaw_2 = weather_2["Warsaw"]
print("Warsaw")
print(
    f"Temperature: {warsaw_2['temp_2']}°C ({weather_description_2(warsaw_2['temp_2'])})")
print(
    f"Wind: {warsaw_2['wind_2']} km/h ({wind_description_2(warsaw_2['wind_2'])})")
print()

print(
    f"Wind: {warsaw_2['wind_2']} km/h ({wind_description_2(warsaw_2['wind_2'])})")

gizycko_2 = weather_2["Gizycko"]
print("Gizycko")
print(
    f"Temperature: {gizycko_2['temp_2']}°C ({weather_description_2(gizycko_2['temp_2'])})")
print(
    f"Wind: {gizycko_2['wind_2']} km/h ({wind_description_2(gizycko_2['wind_2'])})")
print()

zabrze_2 = weather_2["Zabrze"]
print("Zabrze")
print(
    f"Temperature: {zabrze_2['temp_2']}°C ({weather_description_2(zabrze_2['temp_2'])})")
print(
    f"Wind: {zabrze_2['wind_2']} km/h ({wind_description_2(zabrze_2['wind_2'])})")
print()

# ==========================
# Rain (precipitation) support


def rain_description_2(rain_2):
    if rain_2 == 0:
        return "no rain"
    elif rain_2 < 2:
        return "light rain"
    elif rain_2 < 10:
        return "moderate rain"
    else:
        return "heavy rain"


# Classes


class Dog:
    def __init__(self, name, breed="Labrador"):
        self.name = name
        self.breed = breed


class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color


Jerry = Dog(name="Tim")
Jerry.breed
Jerry.name


class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"


# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)        # gpt-3.5-turbo
print(prod_config.model)       # gpt-4
print(prod_config.max_tokens)  # 1000


test_config = APIConfig("test-dev", model="gpt-test-1", max_tokens=1000)

test_config.model = "gpt-test-2"

test_config.model

# Methods: adding behavior


class DataValidator:
    def __init__(self):
        self.errors = []

    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True

    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True

    def get_errors(self):
        return self.errors


# Use the validator
validator = DataValidator()

validator.errors

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']

# Inheritance

# Parent class - general animal


class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def sleep(self):
        return f"{self.name} is sleeping"

# Child class - specific animal


class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"


# Create a dog - using positional argument
my_dog = Dog("Buddy")
# Or with named argument
my_dog2 = Dog(name="Max")

# Dog can do animal things (inherited)
print(my_dog.eat())    # Buddy is eating
print(my_dog.sleep())  # Buddy is sleeping

# Dog can also do dog things
print(my_dog.bark())   # Buddy says woof!


# Class bundles data and methods
class TextProcessor:
    def __init__(self, text):
        self.text = text

    def clean(self):
        self.text = self.text.strip().lower()
        return self

    def remove_punctuation(self):
        self.text = self.text.replace(".", "").replace(",", "")
        return self


# Chain methods on object
processor = TextProcessor(text="  Hello, World.  ")
result = processor.clean().remove_punctuation().text

# super()


class Bird(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def fly(self):
        return f"{self.name} is flying"


bird = Bird("Rio", "Blue")

print(bird.name)   # Rio
print(bird.color)  # Blue
print(bird.eat())  # Rio is eating
print(bird.fly())  # Rio is flying


# Checking inheritance and object types

print(isinstance(my_dog, Dog))     # True
print(isinstance(my_dog, Animal))  # True
print(isinstance(my_dog, Bird))    # False

print(issubclass(Dog, Animal))     # True
print(issubclass(Bird, Animal))    # True
print(issubclass(Dog, Bird))       # False

# Extend a parent method using super()


class Wolf(Animal):
    def eat(self):
        return super().eat() + " meat"


wolf = Wolf("Alpha")

print(wolf.eat())  # Alpha is eating meat


class Rabbit(Animal):
    def eat(self):
        return f"{self.name} is eating carrots"


# Same method, different behavior

animals = [Dog("Buddy"), Wolf("Alpha"), Rabbit("Luna")]

for animal in animals:
    print(animal.eat())

# Buddy is eating
# Tom is eating fish
# Alpha is eating meat
# Luna is eating carrots


# Multilevel inheritance

class Puppy(Dog):
    def play(self):
        return f"{self.name} is playing"


puppy = Puppy("Rocky")

print(puppy.eat())   # Inherited from Animal
print(puppy.bark())  # Inherited from Dog
print(puppy.play())  # Defined in Puppy


load_dotenv()

# Read from environment
api_key = os.environ.get('API_KEY')
database = os.environ.get('DATABASE_URL', 'default.db')

print(f"Using database: {api_key}")
print(f"Using database: {database}")


X


def calculate_total(items):
    total = 0
    for item in items:
        total += item['price']*item['quantity']
    return total


shopping_cart = [{'name': 'apple', 'price': 0.5, 'quantity': 6}, {
    'name': 'banana', 'price': 0.3, 'quantity': 8}]
print(calculate_total(shopping_cart))
