import requests
import time
import random

# --- 1. A CLASSE (O MOLDE) ---
class Pokemon:
    def __init__(self, nome, hp, atk, defense, speed):
        self.nome = nome
        self.hp = hp
        self.hp_max = self.hp
        self.atk = atk
        self.defense = defense
        self.speed = speed
        self.pocoes = 1  # Cada Pokémon começa com 1 poção

    def atacar(self, inimigo):
        sorte = random.uniform(1, 100)
        # --- CENÁRIO 1: ERRO (10%) ---
        if sorte <= 10:
            print(f"💨 {self.nome} tentou atacar, mas errou!")
            return
        # Dano = Ataque - Defesa Inimiga
        dano_base = self.atk - inimigo.defense
        # Garante no mínimo 1 de dano, mas se a defesa for muito alta, bate pouco
        dano_real = max(5, dano_base) # Garante pelo menos 5 de dano pra não ser eterno

        # --- CENÁRIO 2: CRÍTICO (10% de chance) ---
        if sorte >= 90:
            dano_final = dano_real * 2 # DANO DOBRADO!
            print(f"🔥 KABOOM! {self.nome} acertou um GOLPE CRÍTICO!")
        else:
            # --- CENÁRIO 3: NORMAL ---
            # Variação pequena de 80% a 120%
            variacao = random.uniform(0.8, 1.2) 
            dano_final = int(dano_real * variacao)
            print(f"⚔️ {self.nome} atacou com firmeza!")

        # Aplica o dano calculado (seja crítico ou normal)
        inimigo.hp -= dano_final
        print(f"💥 {inimigo.nome} perdeu {dano_final} HP.")

    def tentar_curar(self):
        # 1. Verifica se ainda tem poção no bolso
        if self.pocoes > 0:
            print(f"🎒 {self.nome} usou sua ÚNICA poção!")
            self.hp += 20
            
            # Não deixa passar do máximo
            if self.hp > self.hp_max:
                self.hp = self.hp_max
            
            # Tira a poção do bolso (AQUI QUEBRA O LOOP ETERNO)
            self.pocoes -= 1 
            
            print(f"💊 Recuperou vida! Agora tem {self.hp}/{self.hp_max}")
            return True # Avisa que curou com sucesso
        else:
            return False # Avisa que falhou (sem poções)


# --- 2. A FÁBRICA (INTEGRAÇÃO COM API) ---
def buscar_pokemon_na_api(id_pokemon):
    print(f"... Buscando dados do ID {id_pokemon} na nuvem ...")
    try:
        url = f"https://pokeapi.co/api/v2/pokemon/{id_pokemon}"
        response = requests.get(url)
        
        if response.status_code == 200:
            dados = response.json()
            
            # Mapeando os stats da lista da API
            # 0: hp, 1: attack, 2: defense, 3: sp-atk, 4: sp-def, 5: speed
            stats = dados['stats']
            
            # Cria o Objeto usando os dados reais
            novo_pokemon = Pokemon(
                nome=dados['name'].capitalize(),
                hp=stats[0]['base_stat'],      # HP
                atk=stats[1]['base_stat'],     # Attack
                defense=stats[2]['base_stat'], # Defense
                speed=stats[5]['base_stat']    # Speed
            )
            return novo_pokemon
        else:
            print("❌ Erro: ID não encontrado!")
            return None
    except Exception as e:
        print(f"❌ Erro de conexão: {e}")
        return None

# --- 3. A ARENA (LÓGICA DO JOGO) ---
def iniciar_batalha(p1, p2):
    print(f"\n🔥 --- BATALHA INICIADA --- 🔥")
    print(f"🔴 {p1.nome} (HP: {p1.hp})  VS  🔵 {p2.nome} (HP: {p2.hp})")
    print("-" * 40)
    time.sleep(2)

    turno = 1
    while p1.hp > 0 and p2.hp > 0:
        print(f"\n🔔 --- TURNO {turno} ---")
        
        # Verifica Velocidade
        if p1.speed >= p2.speed:
            primeiro, segundo = p1, p2
        else:
            primeiro, segundo = p2, p1    
            
        # --- PRIMEIRO AGE ---
        # Inteligência Artificial: Se tiver morrendo (30%), tenta curar antes de atacar
        atacou = True
        if primeiro.hp < (primeiro.hp_max * 0.30):
            # Tenta curar. Se conseguir, ele perde a vez de atacar (estratégia!)
            conseguiu_curar = primeiro.tentar_curar()
            if conseguiu_curar:
                atacou = False # Usou o turno pra beber poção
        
        if atacou:
            primeiro.atacar(segundo)
        
        if segundo.hp <= 0: break 
        
        time.sleep(1)
        
        # --- SEGUNDO AGE ---
        atacou_2 = True
        # Mesma lógica pro segundo: tá morrendo? Tenta curar!
        if segundo.hp < (segundo.hp_max * 0.30):
            if segundo.tentar_curar():
                atacou_2 = False

        if atacou_2:
            segundo.atacar(primeiro)

        if primeiro.hp <= 0: break
        
        print(f"   [HP] {p1.nome}: {int(p1.hp)} | {p2.nome}: {int(p2.hp)}")
        print("")
        time.sleep(1)
        turno += 1

    vencedor = p1 if p1.hp > 0 else p2
    print(f"\n🏆 O VENCEDOR É {vencedor.nome}!")

# --- 4. O PROGRAMA PRINCIPAL ---
if __name__ == "__main__":
    print("=== SIMULADOR DE BATALHA POKÉMON ===")
    
    # Input do Usuário 1
    id1 = input("Digite o ID do primeiro lutador: ")
    poke1 = buscar_pokemon_na_api(id1)
    
    if poke1: # Só continua se achou o primeiro
        print(f"✅ {poke1.nome} está pronto para a luta!\n")
        
        # Input do Usuário 2
        id2 = input("Digite o ID do oponente: ")
        poke2 = buscar_pokemon_na_api(id2)
        
        if poke2:
            # Se os dois existem, QUE COMECEM OS JOGOS
            iniciar_batalha(poke1, poke2)
        else:
            print("Cancelando batalha (Lutador 2 inválido).")
    else:
        print("Cancelando batalha (Lutador 1 inválido).")