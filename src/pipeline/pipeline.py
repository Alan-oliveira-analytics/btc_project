import pandas as pd
import numpy as np

import requests

import sys
import os


# Caminho para a raiz do projeto
root_path = os.path.abspath("...")  
if root_path not in sys.path:
    sys.path.append(root_path)

# importa a classe
from src.api.api_connection import crypto_api_connection


api = crypto_api_connection(base_url="https://api.coingecko.com/api/v3/")

dados = api.get_dados(endpoint="simple/price")
print(dados.keys())