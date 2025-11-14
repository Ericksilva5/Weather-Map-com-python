import requests

url = "https://nominatim.openstreetmap.org/search"
weather_url = "https://api.open-meteo.com/v1/forecast"

# Pergunta a cidade ao usuario
def define_lat_long():
    while True:
        try:
            city = input("Digite o nome da sua cidade por favor: ").strip().lower() # Armazena a cidade sem espaços no inicio e fim e em minusculo
            # Parametros para a url
            params = {
                "q": city, # armazena pra url a cidade que o usuario digitou
                "format": "json", # diz que o formato é em json
                "limit": 1, # limnit de ciades que ele vai retorna evitando erros ou seja tras a cidade mais relevante
            }
            # Configura os headers para pesquisa de requisição
            headers = { "User-Agent": "Chrome/122.0.0.0 Safari/537.36" }
            
            # Essa variavel faz o request na url e passa os parametros e os headers
            response = requests.get(url, params=params, headers=headers)
            # Se a pesquisa retornar status 200 (Esta tudo OK)
            if response.status_code == 200:
                data = response.json() # Guaarda os dados na variavel data em um formato json
                # Se o Data tiver 0 caracteres
                if len(data) == 0:
                    print("Cidade não encontrada") # Diz para o usuario que a cidade não foi encontrada
                    continue # Pergunta a cidade novamente
                #Se tudo der certo define a latitude e longitude
                latitude = float(data[0]["lat"])
                longitude = float(data[0]["lon"])
                
                # Mostra ao usuario essas coordenadas
                print(f"Latitude: {latitude}")
                print(f"Longitude: {longitude}")
                
                # Retorna o valor delas
                return latitude, longitude
        # Se caso tudo de errado retorna erro avisando que a API não pegou os dados e pergunta a cidade mais uma vez
        except ValueError:
            print("Erro ao conectar na API.")
            continue

# Função de pegar os dados da API com os parametros latitude e longitude para cereber depois
def get_weather_data(latitude, longitude):
    # Configura os headers que aqui não são obrigatorios porém legal de colocar pra evitar erros futuros
    headers = { "User-Agent": "Chrome/122.0.0.0 Safari/537.36" }
    # Os parametros que quero pegar
    params = {
        "latitude": latitude, # Defino a Latitude
        "longitude": longitude, # Defino a Longitudde
        "current": [
            "temperature_2m", # se refere a temperatura
            "relative_humidity_2m", # se refere a humidade relativa
            "apparent_temperature", # se refere a sensação termica
            "rain", # se refere a se chove ou não
            "wind_speed_10m", # se refere a velocidade do vento
        ],
        "forecast_days": 1, # Define quantos dias de dados a API vai retornar (neste caso 1 apenas (dia de hoje))
    }
    # guarda os valores que pegar na url na variavel response
    response = requests.get(weather_url, params=params, headers=headers)
    # Se retornar status 200
    if response.status_code == 200:
            data = response.json() # Armazena em data os dados no formato json que o python entende
            return data # Retorna esta variavel