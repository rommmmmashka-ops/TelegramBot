import requests
from bs4 import BeautifulSoup

from Config import URL
from Parsers.CityFinder import find_city_url



def get_week_weather(city: str, district: str, region: str):
    
    url = f"{find_city_url(city, district, region)}weekly/"
    
    if not url:
        return "Не вдалося отримати дані. Можливо, такого міста не існує."
    
    page = requests.get(url, headers={
        "User-Agent": "Mozilla/5.0"
    })
    if page.status_code != 200:
        return "Не вдалося отримати дані. Можливо, такого населеного пункту не існує."
    
    soup = BeautifulSoup(page.text, "html.parser")
    

    week = soup.find("div", class_="widget-body")
    
    
    days = week.find_all(class_="day")
    days_sorted = []
    for d in days:
        days_sorted.append(d.get_text())
    #print(days_sorted)
    
    
    temps = week.find("div", class_="widget-row-chart-temperature-air")
    maxtemps = temps.find_all("div", class_="maxt")
    mintemps = temps.find_all("div", class_="mint")
    #print(maxtemps)
    #print(mintemps)
    temps_sorted = []
    for mx, mn in zip(maxtemps, mintemps):
        tmx = int(mx.find("temperature-value")["value"])
        tmn = int(mn.find("temperature-value")["value"])
        temps_sorted.append(f"Температура максимальна: {tmx:+d}°c, мінімальна: {tmn:+d}°c")
    #print(temps_sorted)
    
    
    weather = week.find("div", class_="widget-row-icon")
    #print(weather)
    weather_sorted = []
    for w in weather.find_all("div", class_="row-item"):
        weather_sorted.append(w["data-tooltip"])
    #print(weather_sorted)
    
    result = ""
    for d, w, t in zip(days_sorted, weather_sorted, temps_sorted):
        result += f"{d}\n{w}\n{t}\n\n"
        
    
    return result


def get_today_weather(city: str, district: str, region: str):
    
    if not find_city_url(city, district, region):
        return "Не вдалося отримати дані. Можливо, такого міста не існує."
    
    url = f"{find_city_url(city, district, region)}"
    
    page = requests.get(url, headers={
        "User-Agent": "Mozilla/5.0"
    })
    if page.status_code != 200:
        return "Не вдалося отримати дані. Можливо, такого міста не існує."
    
    soup = BeautifulSoup(page.text, "html.parser")
    

    day = soup.find("div", class_="widget-body")
    
    datetime = day.find("div", class_="widget-row widget-row-datetime-time")
    datetime_sorted = []
    for d in datetime.find_all("span"):
        datetime_sorted.append(d.get_text())
    #print(datetime_sorted)
    
    
    temps = day.find("div", class_="values")
    temps_sorted = []
    for t in temps.find_all("temperature-value"):
        temps_sorted.append(int(t["value"]))
    #print(temps_sorted)
    
    
    weather = day.find("div", class_="widget-row widget-row-icon")
    weather_sorted = []
    for w in weather.find_all("div", class_="row-item"):
        weather_sorted.append(w["data-tooltip"])
    #print(weather_sorted)
    
    
    result = ""
    for d, w, t in zip(datetime_sorted, weather_sorted, temps_sorted):
        result += f"{d}\n{w}\n{t:+d}°c\n\n"
        
    
    return result


def get_tomorrow_weather(city: str, district: str, region: str):
    
    if not find_city_url(city, district, region):
        return "Не вдалося отримати дані. Можливо, такого міста не існує."
    url = f"{find_city_url(city, district, region)}tomorrow/"
    
    page = requests.get(url, headers={
        "User-Agent": "Mozilla/5.0"
    })
    if page.status_code != 200:
        return "Не вдалося отримати дані. Можливо, такого міста не існує."
    
    soup = BeautifulSoup(page.text, "html.parser")
    

    day = soup.find("div", class_="widget-body")
    
    datetime = day.find("div", class_="widget-row widget-row-datetime-time")
    datetime_sorted = []
    for d in datetime.find_all("span"):
        datetime_sorted.append(d.get_text())
    #print(datetime_sorted)
    
    
    temps = day.find("div", class_="values")
    temps_sorted = []
    for t in temps.find_all("temperature-value"):
        temps_sorted.append(int(t["value"]))
    #print(temps_sorted)
    
    
    weather = day.find("div", class_="widget-row widget-row-icon")
    weather_sorted = []
    for w in weather.find_all("div", class_="row-item"):
        weather_sorted.append(w["data-tooltip"])
    #print(weather_sorted)
    
    
    result = ""
    for d, w, t in zip(datetime_sorted, weather_sorted, temps_sorted):
        result += f"{d}\n{w}\n{t:+d}°c\n\n"
        
    
    return result