from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

INDEX_URL = (
    "https://raw.githubusercontent.com/andres-munoz/RECINF-Project/"
    "refs/heads/main/index.html"
)
TIMEOUT = 10

# Descarga una URL y devuelve su contenido en bytes, o None si falla.
def fetch(url):
    try:
        response = requests.get(url, timeout=TIMEOUT) #Descarga la URL y la guarda en response
        response.raise_for_status() #Saltamos al except si ocurre una excepción
        return response.content
    except requests.exceptions.RequestException as error:
        print(f"  [ERROR] {url}: {error}")
        return None


# Devuelve la lista de nuevos links para descargar y añadir al corpus
def parse_index(html_bytes, base_url):
    soup = BeautifulSoup(html_bytes, "html.parser") #Convertimos a objeto soup el html
    links = soup.select("li a[href]") #Obtenemos las etiquetas que cumplen el patrón

    entries = []
    for link in links:
        href = link["href"] #Obtenemos la ruta relativa

        parts = href.split("/")
        doc_id = parts[-1] #Obtenemos el id del documento

        url = urljoin(base_url, href) #Obtenemos su URL completa
        entries.append((doc_id, url)) #Guardamos el id del documento junto con su URL completa

    return entries


def run_crawler(corpus_dir):
    corpus_dir.mkdir(exist_ok=True) #Si no existe la carpeta corpus, la crea, si existe, no hace nada

    print("Leyendo el index.html...")
    html = fetch(INDEX_URL) #Obtenemos el contenido de index.html
    if html is None:
        print("No se pudo leer el index.html.")
        return

    entries = parse_index(html, INDEX_URL) #Obtenemos la lista de documentos

    downloaded = 0
    existing = 0
    errors = 0

    for doc_id, url in entries:
        destination = corpus_dir / doc_id #Carpeta donde guardaremos el documento, en la carpeta corpus

        if destination.exists(): #Si el documento ya está en la carpeta, nos los saltamos, no lo descargamos
            print("  [YA EXISTE]  " + doc_id)
            existing = existing + 1
            continue

        content = fetch(url) #El documento NO estaba en la carpeta, lo descargamos y obtenemos su contenido

        if content is None: #Error al descargar el documento
            errors = errors + 1
            continue

        destination.write_bytes(content) #Escribe en la ruta destino el contenido
        print("  [DESCARGADO] " + doc_id)
        downloaded = downloaded + 1

    print("")
    print("Entradas en el index: " + str(len(entries)))
    print("Descargadas: " + str(downloaded))
    print("Ya existentes: " + str(existing))
    print("Errores: " + str(errors))