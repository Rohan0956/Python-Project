# from win32com.client import Dispatch
# import json
# import requests

# city = input("Enter the city name: \n")

# url = f"http://api.weatherapi.com/v1/current.json?key=30bbeb4aaefd4f62939150515251408&q={city}"

# r = requests.get(url)
# # print(r.text)

# weatherdic = json.loads(r.text)
# w = weatherdic["current"]["temp_c"]
# c = weatherdic["current"]["condition"]["text"]


# speak = Dispatch("SAPI.SpVoice").Speak

# speak(f"The temperture of {city} is {w} temp and condition  is {c}")
# print(w , c)

from win32com.client import Dispatch
import json
import requests
import phonenumbers
from phonenumbers import timezone,geocoder,carrier

number=input("Enter your number with +__: ")
phone= phonenumbers.parse(number)
time=timezone.time_zones_for_number(phone)
car= carrier.name_for_number(phone,"en")
city=geocoder.description_for_number(phone,"en")
print(phone)
print(time)
print(car)
print(city)

# city = input("Enter the city name: \n")

url = f"http://api.weatherapi.com/v1/current.json?key=30bbeb4aaefd4f62939150515251408&q={city}"

r = requests.get(url)
# print(r.text)

weatherdic = json.loads(r.text)
w = weatherdic["current"]["temp_c"]
c = weatherdic["current"]["condition"]["text"]


speak = Dispatch("SAPI.SpVoice").Speak

speak(f"The temperture of {city} is {w} temp and condition  is {c}")
print(w , c)