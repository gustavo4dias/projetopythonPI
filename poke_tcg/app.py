# 1. Importa a classe Flask
from flask import Flask, render_template, jsonify
import requests  # Importa a biblioteca requests
import random  # <-- Adicione random

# 2. Cria uma instância do aplicativo Flask
# __name__ informa ao Flask onde procurar por arquivos (como templates)
app = Flask(__name__)
# URL da PokeAPI para pegar os 151 primeiros Pokémon
POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon?limit=151"

def carregar_dados_pokemon():
    """Busca os dados dos 151 Pokémon na PokeAPI."""
    try:
        response = requests.get(POKEAPI_URL)
        response.raise_for_status()  # Lança um erro se a requisição falhar
        
        data = response.json()  # Converte a resposta JSON em um dicionário Python
        resultados = data['results']  # Pega a lista de Pokémon
        
        lista_pokemon = []
        # Enumera os resultados para obter um índice (começando em 1)
        for i, poke in enumerate(resultados):
            pokemon_id = i + 1
            lista_pokemon.append({
                'id': pokemon_id,
                'nome': poke['name'].title(),  # 'bulbasaur' -> 'Bulbasaur'
                'capturado': False  # Por padrão, o usuário não tem nenhum
            })
        return lista_pokemon
    
    except requests.RequestException as e:
        print(f"Erro ao buscar dados da PokeAPI: {e}")
        return []  # Retorna lista vazia em caso de erro

LISTA_GLOBAL_POKEMON = carregar_dados_pokemon()

@app.route('/')
def index():
    
    nome_treinador = 'Gustavo Dias'
    cidade = 'Fatec City'
      # Lista de dicionários: nossos dados temporários
    pokemons = carregar_dados_pokemon()
    

    return render_template('index.html',
                           nome_html=nome_treinador,
                           cidade=cidade)
    # 4. ...execute esta função e retorne a resposta."
    return '!<b>Olá, Mestre Pokémon! Bem-vindo ao PokéBooster TCG!<b>!'

# --- NOVA ROTA DE API ---
@app.route('/api/pokemon')
def api_pokemon():
    """Retorna a lista completa de 151 Pokémon como JSON."""
    if not LISTA_GLOBAL_POKEMON:
        return jsonify({'erro': 'Falha ao carregar dados dos Pokémon'}), 500
    
    return jsonify(LISTA_GLOBAL_POKEMON)

@app.route('/abrir_pacote', methods=['POST'])
def abrir_pacote():
    """Sorteia 4 cartas da lista global e as retorna como JSON."""
    try:
        if not LISTA_GLOBAL_POKEMON:
            # Caso a API tenha falhado na inicialização
            return jsonify({'erro': 'Falha ao carregar dados dos Pokémon'}), 500
        
        # Usamos random.sample para sortear 4 cartas ÚNICAS
        cartas_sorteadas = random.sample(LISTA_GLOBAL_POKEMON, 4)
        
        # Retornamos os dados das 4 cartas em formato JSON
        return jsonify({'cartas': cartas_sorteadas})
    
    except Exception as e:
        # Captura qualquer erro inesperado
        return jsonify({'erro': str(e)}), 500

@app.route('/fatec>')
def retorna_fatec():
    return 'Você escreveu o nome do pokemon: <b>fatec</b>'

# 5. Garante que o servidor só rode quando executarmos o script diretamente
if __name__ == '__main__':
    # app.run() inicia o servidor de desenvolvimento
    # debug=True reinicia o servidor automaticamente quando salvamos o arquivo
    app.run(debug=True)