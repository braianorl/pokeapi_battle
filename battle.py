import time
import random

# 1. O MOLDE (A Classe)
# Aqui definimos o que TODO pokemon tem que ter.
class Pokemon:
    def __init__(self, nome, hp, atk, defense, speed):
        self.nome = nome
        self.hp = hp
        self.hp_max = hp # Guardamos o maximo para saber se ta cheio
        self.atk = atk
        self.defense = defense
        self.speed = speed

    def atacar(self, inimigo):
        # Lógica de Dano: Ataque - Defesa Inimiga
        dano_base = self.atk - inimigo.defense
        
        # Garante no mínimo 1 de dano (se a defesa for muito alta)
        dano_real = max(1, dano_base)
        
        # Fator aleatório (Sorte entre 80% e 120%)
        sorte = random.uniform(0.8, 1.2)
        dano_final = int(dano_real * sorte)
        
        # Aplica o dano no inimigo
        inimigo.hp -= dano_final
        
        print(f"⚔️ {self.nome} atacou!")
        print(f"💥 {inimigo.nome} perdeu {dano_final} HP.")

# 2. A LÓGICA DA LUTA (O Juiz)
def batalha_simples(p1, p2):
    print(f"\n--- 🏟️ BATALHA: {p1.nome} VS {p2.nome} ---")
    print(f"Status P1: HP {p1.hp} | ATK {p1.atk} | DEF {p1.defense} | SPD {p1.speed}")
    print(f"Status P2: HP {p2.hp} | ATK {p2.atk} | DEF {p2.defense} | SPD {p2.speed}")
    print("------------------------------------------\n")
    time.sleep(2)

    turno = 1
    
    while p1.hp > 0 and p2.hp > 0:
        print(f"=== TURNO {turno} ===")
        
        # Lógica de Velocidade: Define quem é Rápido e quem é Lento neste turno
        # (Se empatar, o p1 ganha a prioridade só pra simplificar)
        if p1.speed >= p2.speed:
            primeiro, segundo = p1, p2
        else:
            primeiro, segundo = p2, p1
            
        # --- PRIMEIRO ATAQUE ---
        primeiro.atacar(segundo)
        if segundo.hp <= 0: break # Se morreu, acaba o turno agora
        
        time.sleep(1) # Pausa pra ler
        
        # --- SEGUNDO ATAQUE (A Vingança) ---
        segundo.atacar(primeiro)
        if primeiro.hp <= 0: break
        
        # Resumo do Round
        print(f"   [HP Restante] {p1.nome}: {max(0, p1.hp)} | {p2.nome}: {max(0, p2.hp)}")
        print("")
        time.sleep(1.5)
        turno += 1

    # FIM DA LUTA
    vencedor = p1 if p1.hp > 0 else p2
    print(f"\n🏆 O VENCEDOR É {vencedor.nome} com {vencedor.hp} de HP restante!")

# 3. CRIANDO OS LUTADORES (Instanciando)
if __name__ == "__main__":
    # Nome, HP, Atk, Def, Spd
    # Criei um Charizard ofensivo
    charizard = Pokemon("Charizard", hp=280, atk=60, defense=30, speed=80)
    
    # Criei um Blastoise defensivo (Tanque)
    blastoise = Pokemon("Blastoise", hp=300, atk=40, defense=55, speed=40)

    # FIGHT!
    batalha_simples(charizard, blastoise)