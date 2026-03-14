import phonenumbers
import geocoder 
number = input("Enter your mobile number with Country: ")
pnum = phonenumbers.parse(number)
print(pnum)
print("I am here.")
from phonenumbers import carrier
vendor = phonenumbers.parse(number)
location = carrier.name_for_number(vendor,"en")
print(location)
from opencage.geocoder import OpenCageGeocode
key = "04ba4505110040b88ecb73a1cfe4c570"
geocoder = OpenCageGeocode(key)
query = str(location)
result = geocoder.geocode(query)
lat = result[0]['geometry']['lat']
lng = result[0]['geometry']['lng']
print(lat,lng)
import folium
ourmap = folium.Map(location = [lat,lng])
folium.Marker([lat,lng],popup=location).add_to(ourmap)
ourmap.save('ourlocation.html')
print("Your Mobile Location is saved successfully at Python Location.")