import requests
from bs4 import BeautifulSoup


def scrape_bbc_news():

    url = "https://www.bbc.com/news"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() 
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the webpage: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    headlines = soup.find_all('h2')
    
    corpus = []
    
    for headline in headlines:
        text = headline.get_text(strip=True)
        if len(text) > 15 and text not in corpus:
            corpus.append(text)

    print(f"Successfully extracted {len(corpus)} headlines.")

    filename = "bbc_news_corpus.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for item in corpus:
            file.write(item + "\n")
            

if __name__ == "__main__":
    scrape_bbc_news()