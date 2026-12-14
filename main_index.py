from pathlib import Path
from src.indexing.crawler import run_crawler

CORPUS_DIR = Path("corpus") #Obtiene la ruta relativa desde este fichero

run_crawler(CORPUS_DIR)