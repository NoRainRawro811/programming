import requests
# Name: NoRainRawro811 
# Test description: Testing to collect data from the internet to see if I can do it. 

url = "https://toscrape.com/"
response = requests.get(url)

if response.status_code == 200:
    print(response.text)
else:
    print("Didn't work :/")