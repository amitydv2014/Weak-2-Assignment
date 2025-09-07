import requests
from bs4 import BeautifulSoup
import csv

# step 1 : fetch only the First webpage and parse the response
url = "http://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# step 2 : extracted all quotes, authors
quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")
links = soup.find_all("a", href=True)

data = []
for i in range(len(quotes)):
    quote = quotes[i].get_text(strip=True)
    quote = quote.replace("“", "").replace("”", "")
    author = authors[i].get_text(strip=True)
    author_link = "http://quotes.toscrape.com" + authors[i].find_next("a")["href"]

# step 3 :fetching author details
    author_page = requests.get(author_link)
    a_soup = BeautifulSoup(author_page.text, "html.parser")
    birth_date = a_soup.find("span", class_="author-born-date").get_text(strip=True)
    birth_place = a_soup.find("span", class_="author-born-location").get_text(strip=True)

#saving in data
    data.append([quote, author, birth_date, birth_place, len(quote)])

# step 4 : save into CSV
with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["quote", "author", "birth_date", "birth_place", "length"])
    writer.writerows(data)

# step 5 : finding the shortest and longest
shortest = min(data, key=lambda x: x[4])
longest = max(data, key=lambda x: x[4])

print("Shortest:", shortest[0], "—", shortest[1])
print("Longest:", longest[0], "—", longest[1])
