'''
MISSÃO:
Eu tenho de escrever um programa onde ele exibe um menu onde tera as opções: definir coordenada e ver monitoramento
Ao clicar em definir coordenadas ele abre um segundo menu onde pergunta as coordenadas no caso Latitude e Longitude
Após isso ele retorna ao menu original
Se escolher a opção monitoramento, ele abrirar um menu informando: temperatura, humidade, velocidade do vento, temperatura aparente, e se esta chovendo ou não
Se ele voltar ao menu original e escolher novamente definir coordenadas ele poderá trocar as coordenadas para outra e assim por diante.
Se o usuario digita: "q", "Sair", "quit", "exit", "close" ou qualquer coisa parecida o programa salva as coordenadas 
num arquivo json para quando for reaberto ele lembar qual o local dos dados
'''
'''
FLUXO DE CODIGO:
Roda um loop onde mostra o menu 1
Se clicar na opção 1(Definir coordenadas) pergunta a cidade
A cidade é convertida em Lati e Long
Após isso volta ao menu 1
Se clicar opção 2(Monitoramento)
Abre um menu onde printa no terminal as informações: Temperatura, Hora, Chuva(True ou False) Velocidade do vento, Humidade relativa e sensação termica
Se digitar "q", "quit", "Exit", "Close", "Sair", "Salir", etc volta ao menu 1
se fizer isso novamente ele salva as coordenadas num json para quando abrir novamente não precisar digitar novamente as coordenadas
'''


from logic import define_lat_long, get_weather_data # Importa as funções do arquivo logic.py
from datetime import datetime # Importa o datetime pra pegar a data do pc

import time # Importa a lib time pra adiconar delays
import msvcrt # Lib que detecta se o usuario clicou em alguma tecla
import os # Lib que permite mexer no sistema operacional

# Função pra printar o dashboard de dados
def print_dashboard(data):
    """Exibe os dados do clima de forma organizada"""
    current = data.get("current_weather", data.get("current", {})) # Pega o json que é o Data e pega os dados em current e armazena na variavel current
    
    # Lista dos dados pegos usando a variavel current que armazena Current dentro de data
    temp = current.get("temperature_2m") # Variavel de temperatura
    hum = current.get("relative_humidity_2m") # Variavel de humidade
    vento = current.get("wind_speed_10m") # Variavel de velocidade do vento
    chuva = current.get("rain") # Varivael de se está chovendo ou não
    apparent = current.get("apparent_temperature") # Variavel de sensação termica

    hora = datetime.now().strftime("%H:%M:%S") # armazena a hora do despositivo usando a lib datetime
    
    # Printa aas variaveis
    print(f"Hora da leitura: {hora}")
    print(f"Temperatura: {temp}°C")
    print(f"Sensação térmica: {apparent}°C")
    print(f"Humidade: {hum}%")
    print(f"Vento: {vento} km/h")
    print(f"Chuva: {'Sim' if chuva and chuva > 0 else 'Não'}")

# DashBoard do menu principal
menu = """
╔════════════════════════════════╗
║         DASHBOARD MENU         ║
╠════════════════════════════════╣
║  1 - Definir Coordenadas       ║
║  2 - Monitoramento             ║
║  3 - Sair                      ║
╚════════════════════════════════╝
"""

# Print bonitinho das escolhas
option1 = """
╔════════════════════════════════╗
║       Escolha uma opção        ║
╚════════════════════════════════╝
"""

# Define as variaveis como None de começo
lat, lon = None, None


# Loop principal
while True:
    print(menu) # Printa o menu
    # Try
    try:
        menuOption = int(input(f"{option1}: ")) # Printa o texto de pergunta bonitinho e armazena na varivel menuOption
    # Se der erro volta a tentar
    except ValueError:
        print("Digite um número válido.") # Texto explicando o erro
        continue # Continua o loop
    # Se menuOption for = a 1
    if menuOption == 1:
        coords = define_lat_long() # Executa esta função e salva os returns dela em uma tupla(pacote) chamado coords
        if coords is None:
            continue  # volta ao menu se cidade não encontrada
        lat, lon = coords
    # Se caso menuOption for = 2
    elif menuOption == 2:
        # se lat e lon estiverem vazias
        if lat is None or lon is None:
            print("Defina as coordenadas primeiro!") # Avisa ao usuario que ele ainda não definiu as coordenadas
            continue # Continua o loop e volta a pergunta a opção no caso mostrar o menu
        
        # Caso ja lat e lon ja estejam definidas
        print("\nPressione 'q' a qualquer momento para voltar ao menu...") # Avisa ao usuario que pra parar de exibir os valores e so clicar "q"
        # Looping de exibição dos dados
        while True:
            data = get_weather_data(lat, lon) # Armazena na variavel data os dados passados pelo json e passa como parametros a lat o lon
            
            if data:
                os.system("cls")  # limpa a tela no Windows
                print_dashboard(data)

            # Sai se o usuário apertar 'q'
            if msvcrt.kbhit():
                key = msvcrt.getch().decode('utf-8').lower()
                if key == 'q':
                    break

            time.sleep(1)  # atualiza 1 vez por segundo

    elif menuOption == 3:
        print("Saindo...")
        break

    else:
        print("Opção inválida. Digite 1, 2 ou 3.")