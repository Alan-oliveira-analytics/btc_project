import pandas as pd
import numpy as np

import requests

import sys
import os

from pathlib import Path

""" ----------------CONFIGURAÇÃO DE CAMINHO---------------- """
def create_directory(path: Path):
    try:
        path.mkdir(parents=True, exist_ok=True)

    except PermissionError as e:
        print(f'[PERMISSION ERROR] Não foi possível criar: {path}')
        raise

    except OSError as e:
        print(f'[OS ERROR] Erro geral ao criar: {path}')
        raise
    
    else:
        print(f'[OK] Diretório {path} pronto.')


DATA_DIR = Path(__file__).resolve().parents[2] / "data"
create_directory(DATA_DIR)


    
""" ----------------IMPORTAÇÃO CLASSE---------------- """
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
from src.api.api_connection import crypto_api_connection

""" ----------------Coletando dados---------------- """


api = crypto_api_connection(base_url="https://api.coingecko.com/api/v3/")

dados = api.get_dados(endpoint="coins/bitcoin/market_chart/range", params={'id': 'bitcoin', 'vs_currency': 'usd', 'from': 1723334400, 'to': 1754651826, 'precision': '2'})


data = pd.DataFrame(dados['prices'], columns=['timestamp', 'price'])


data['timestamp'] = data['timestamp'].apply(lambda x: pd.to_datetime(x, unit='ms'))

data.to_csv('./data/bitcoin_prices.csv', index=False)