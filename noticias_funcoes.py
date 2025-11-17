import requests
from bs4 import BeautifulSoup

def ultimas_noticias():
    url = "https://news.google.com/rss?gl=BR&hl=pt-BR&ceid=BR:pt-419"
    site = requests.get(url)
    noticias = BeautifulSoup(site.text, 'xml') 
    titulos = []
    for item in noticias.find_all('item')[:5]: 
        titulo = item.title.text
        titulos.append(titulo)

    return titulos