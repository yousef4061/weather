import requests

API_KEY = ""

print("...در حال آماده سازی")

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        temp = data["current_condition"][0]["temp_C"]
        feels = data["current_condition"][0]["FeelsLikeC"]
        desc = data["current_condition"][0]["weatherDesc"][0]["value"]
        humidity = data["current_condition"][0]["humidity"]
        
        print("\n" + "="*30)
        print(f"     🌍 {city.capitalize()}")
        print("="*30)
        print(f"🌤️ وضعیت: {desc}")
        print(f"🌡️ دما: {temp}°C (احساس: {feels}°C)")
        print(f"💧 رطوبت: {humidity}%")
        print("="*30 + "\n")
        
    except:
        print("❌ مشکلی پیش اومد (اینترنت چک کن یا شهر رو درست بنویس)!\n")

while True:
    city = input("اسم شهر (مثل Tehran یا London) یا 'خروج': ")
    if city.lower() in ["خروج", "exit"]:
        print("👋 خداحافظ!")
        break
    if city.strip() == "":
        continue
    get_weather(city)