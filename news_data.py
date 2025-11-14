import requests
from bs4 import BeautifulSoup

def get_news():
    url = "https://www.delfi.lv"
    response = requests.get(url=url)
    soup = BeautifulSoup(response.text, "lxml")

    # there are all titles
    all_titiles_tag = soup.find_all("h4", class_="headline__title")
    all_titiles = [title.find('span').text for title in all_titiles_tag]

    # there are all links
    all_links = [(url + link.find("a").get("href")) for link in all_titiles_tag]

    # there are all images
    images_tag = soup.find_all("img", class_="headline__image img-fluid w-100")
    images = [img.get('src') for img in images_tag]

    # функция zip() очень удобно пакует данные по картежам, если я передаю например 2 списка с одинаковым коллисчеством эллементов, то он создает картежи в которых лежат элементы с одинаковыми индексавми
    tuples_list = zip(all_titiles, all_links, images)
    
    # for tup in tuples_list:
    #     print()
    #     print(tup[0])
    #     print(tup[1])
    #     print(tup[2])
    #     print()
    
    return tuples_list

