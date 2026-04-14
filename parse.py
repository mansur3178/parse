from selenium import webdriver
from bs4 import BeautifulSoup
import time


driver = webdriver.Chrome()


url = "http://books.toscrape.com/"
driver.get(url)

time.sleep(3)  


html = driver.page_source


driver.quit()


soup = BeautifulSoup(html, "html.parser")

books = soup.find_all("article", class_="product_pod")

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.p["class"][1] 

    print(f"Название: {title}")
    print(f"Цена: {price}")
    print(f"Рейтинг: {rating}")
    print("-" * 30)
