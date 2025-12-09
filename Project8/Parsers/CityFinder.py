import requests
from bs4 import BeautifulSoup

from Config import URL




def find_city_url(city: str, district: str, region: str):
    
    print(city, district, region)
    
    oblast = ""
    distr = ""
    href = ""
    page1 = requests.get(f"{URL}/catalog/ukraine/", headers={
            "User-Agent": "Mozilla/5.0"
        })
    soup1 = BeautifulSoup(page1.text, "html.parser")
    catalog = soup1.find_all("a", class_="catalog-group-item")
    for obl in catalog:
        obltxt = obl.find("span").get_text().lower().split()
        #print(obltxt)
        if region.lower() == obltxt[0]:
            oblast = obl["href"]
            #print(oblast)
            break

    
    page2 = requests.get(f"{URL}{oblast}", headers={
            "User-Agent": "Mozilla/5.0"
        })
    soup2 = BeautifulSoup(page2.text, "html.parser")
    catalog = soup2.find_all("a", class_="catalog-group-item")
    for d in catalog:
        dtxt = d.find("span").get_text().lower().split()
        #print(d.find("span").get_text().lower().strip())
        if district.lower() == dtxt[0]:
            distr = d["href"]
            #print(distr)
            break
    
    
    page3 = requests.get(f"{URL}{distr}", headers={
            "User-Agent": "Mozilla/5.0"
        })
    soup3 = BeautifulSoup(page3.text, "html.parser")
    catalog = soup3.find_all("a", class_="catalog-group-item")
    for c in catalog:
        #print(c.find("span").get_text().lower().strip())
        if city.lower() == c.find("span").get_text().lower().strip():
            href = c["href"]
            #print("OK")
            break
    
    
    print(href)
    if href:
        return f"{URL}/{href}"
    

def regions_dict():
    result = {}

    page = requests.get(f"{URL}/catalog/ukraine/", headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(page.text, "html.parser")
    
    catalog = soup.find("div", class_="catalog-list-alphabetical")
    oblasts = catalog.find_all("a", class_="catalog-group-item")
    #print(obl_hrefs)

    for obl in oblasts:
        obl_name = obl.find("span").get_text().strip()
        obl_href = obl["href"]
        #print(obl_name)

        result[obl_name.replace("'", "`")] = []

        page2 = requests.get(f"{URL}{obl_href}", headers={"User-Agent": "Mozilla/5.0"})
        soup2 = BeautifulSoup(page2.text, "html.parser")
        catalog2 = soup2.find("div", class_="catalog-list-alphabetical")
        
        dists = catalog2.find_all("a", class_="catalog-group-item")
        #print(dists)

        for dist in dists:
            dist_name = dist.find("span").get_text().strip()
            result[obl_name].append(dist_name.replace("'", "`"))

    return result


def save_file(data, filename="Data.py"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("regions = ")
        f.write(repr(data))
    print(data)



    