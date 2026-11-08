from bs4 import BeautifulSoup
import requests
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')

def find_books():
        
    html_file=requests.get('https://books.toscrape.com/catalogue/category/books/mystery_3/index.html').text
    soup = BeautifulSoup(html_file, 'lxml')
    books= soup.find_all('li', class_='col-xs-6 col-sm-4 col-md-3 col-lg-3')

    for  index, book in enumerate(books):    
        a_tag = book.h3.find('a')
        book_name = a_tag['title']
        book_price = book.find('p', class_='price_color').text.replace('Â', '').strip()
        with open(f'Books/{index}.text', 'w', encoding='utf-8') as f:
            f.write(f"{book_name} is {book_price} \n")
        print(f'File saved: {index}')

if __name__=="__main__":
    while True:
        find_books()
        time_wait=10
        print(f'Waiting {time_wait} minutes')
        time.sleep(time_wait*60)