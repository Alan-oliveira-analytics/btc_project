import requests # biblioteca mais comum para consumir API em python

class crypto_api_connection:
    def __init__ (self, base_url: str, token: str = "CG-wqpyS6MpvAFHJo8tJaeE12mG"):
        self.base_url = "https://api.coingecko.com/api/v3/"
        self.headers = {
            "Accept": "application/json"
        }
        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def get_dados(self, endpoint: str, params: dict = None):
        url = f"{self.base_url}/{endpoint}"
        params = {"vs_currencies": "usd"}
        response = requests.get(url, headers=self.headers, params=params)
        
        if response.status_code == 200: # esse 200 é o "ok"
            print('Requisição bem sucedida!')
            return response.json() #retorna a resposta
        else:
            raise Exception(f'Erro {response.status_code}: {response.text}') # caso dê erro para verificarmos o que aconteceu
        
