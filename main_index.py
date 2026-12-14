from pathlib import Path

from src.common.config import load_config, get_crawler_mode
from src.indexing.crawler import run_crawler, should_run_crawler

CORPUS_DIR = Path("corpus")
SAVED_INDEX = Path("index_saved.html")

config = load_config()
mode = get_crawler_mode(config)

if should_run_crawler(mode, CORPUS_DIR, SAVED_INDEX):
    run_crawler(CORPUS_DIR, SAVED_INDEX)