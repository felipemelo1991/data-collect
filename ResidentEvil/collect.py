# %%
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Sec-Fetch-Site': 'none',
    'Referer': 'https://www.residentevildatabase.com/personagens/',
    'Sec-Fetch-Mode': 'navigate',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.3 Safari/605.1.15',
    'Accept-Language': 'en-GB,en-US;q=0.9,en;q=0.8',
    'Sec-Fetch-Dest': 'document',
    'Priority': 'u=0, i',
}

def get_contenc(url):
    resp = requests.get(url, headers=headers) 
    return resp


def get_basic_infos(soup):
    div_page = soup.find("div", class_ = "td-page-content")

    paragrafo = div_page.find_all("p")[1]
    ems = paragrafo.find_all("em")
    data = {}
    for i in ems:
        chave, valor, *_ = i.text.split(":")
        data[chave] = valor
    
    return data

def get_aparicoes(soup):
    lis = (soup.find("div", class_ = "td-page-content")
            .find("h4")
            .find_next()
            .find_all("a"))
    aparicoes = [i.text for i in lis]
    return aparicoes


def get_personagem_info(url):

    resp = get_contenc(url)
    if resp.status_code != 200:
        print("Nao foi possivel acessar os dados")
        return {}
    else:
        soup = BeautifulSoup(resp.text,features="html.parser")
        data = get_basic_infos(soup)
        data["Aparicoes"] = get_aparicoes(soup) 

        return data
    
def get_links():
    url = 'https://www.residentevildatabase.com/personagens/'
    resp = requests.get(url=url, headers=headers)
    soup_personagens = BeautifulSoup(resp.text, features="html.parser")
    ancoras = (soup_personagens.find("div", class_="td-page-content")
                               .find_all("a"))
    links = [i["href"] for i in ancoras]

    return links

#%%
links = get_links()
data = []
for i in tqdm(links):
    d = get_personagem_info(i)
    d["link"] = i
    data.append(d)
# %%
