import configparser

VALID_CRAWLER_MODES = ["always","never","auto"]

#Carga la configuración de config.ini
def load_config(path="config.ini"):
    parser = configparser.ConfigParser()
    parser.read(path, encoding="utf-8")
    return parser

#Devuelve el modo del crawler
def get_crawler_mode(config):
    mode = config["crawler"]["mode"].strip().lower()

    if mode not in VALID_CRAWLER_MODES:
        valid = ", ".join(VALID_CRAWLER_MODES)
        raise ValueError("Valor no válido para crawler.mode: '" + mode + "'. Valores permitidos: " + valid)

    return mode