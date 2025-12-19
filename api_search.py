import requests

def get_dois_pokemons_teste():
    # Lista manual de IDs que você quer testar
    idConsulta = input("Digite os IDs dos pokémons para consulta: ")
    ids_para_teste = [int(i.strip()) for i in idConsulta.split(',') if i.strip()]

    lista_teste = []

    for pokemonNumber in ids_para_teste:
        url = f"https://pokeapi.co/api/v2/pokemon/{pokemonNumber}"
        dados = requests.get(url).json()
        
        # Pegando só o essencial
        pokemon = {
            'nome': dados['name'].capitalize(),
            'id': dados['id'],
            # Pega o primeiro tipo e deixa maiúsculo
            'tipo': dados['types'][0]['type']['name'].capitalize(),
            'peso': dados['weight']/10,
            'altura': dados['height']/10,
            'stats': {
                'hp': dados['stats'][0]['base_stat'],
                'attack': dados['stats'][1]['base_stat'],
                'defense': dados['stats'][2]['base_stat'],
                'special-attack': dados['stats'][3]['base_stat'],
                'special-defense': dados['stats'][4]['base_stat'],
                'speed': dados['stats'][5]['base_stat'],
            }
        }
        
        lista_teste.append(pokemon)

    return lista_teste

# --- RODANDO --- #

if __name__ == "__main__":
    resultado = get_dois_pokemons_teste()
    for p in resultado:
        print(f"\n--- {p['nome']} (ID: {p['id']}) ---")
        print(f"Tipo: {p['tipo']}")
        print(f"Dimensões: {p['altura']}m | {p['peso']}kg")
        print("STATUS DE BATALHA:")
        for stat_nome, valor in p['stats'].items():
            # .ljust(15) serve para alinhar o texto criando colunas perfeitas
            print(f"  > {stat_nome.capitalize().ljust(15)}: {valor}")