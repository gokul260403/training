import requests
api_key = "e688b25786dc40be8dc22f273326f037"   
country = "us"       
category = "health"   

url = f"https://newsapi.org/v2/top-headlines?country={country}&category={category}&apiKey={api_key}"
#url = f"https://newsapi.org/v2/top-headlines?&category={category}&apiKey={api_key}"
response = requests.get(url)
data = response.json()

if data.get("articles"):
    print(f"\n Top {category.upper() } News Headlines ({country.upper()}):")
    #print(f"\n Top {category.upper() } News Headlines:")
    print("-" * 60)
    for i, article in enumerate(data["articles"][:5] , start=1):
        print(f"{i}. {article['title']}")
        print(f" Source: {article['source']['name']}")
        print(f" URL: {article['url']}\n")
else:
    print("No news articles found.")
