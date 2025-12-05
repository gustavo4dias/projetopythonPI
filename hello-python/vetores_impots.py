import random

#vetor para armazenar as apostas
apostas_jogador = []

print("--- Mega Sena da Fatec Jahu ---")
print("\nEscolha seus 6 números\n")

#a função len() retorna o tamanho de um vetor
while len(apostas_jogador) < 6:
    aposta = int(input(f"Digite o {len(apostas_jogador) + 1}º número: "))

    if (aposta < 1 or aposta > 60):
        print("ERRO: O número deve estar entre 1 e 60!")

    # in verifica se um valor esta presente no vetor
    elif aposta in apostas_jogador:
        print("ERRO: Você já escolheu esse número")

    else:
        #append adiciona um elemento no vetor
        apostas_jogador.append(aposta)

apostas_jogador.sort() #Ordena os números escolhindos

# Parte 2 - Realizar o sorteio

# Cria uma lista de números possíveis
# range gera números de um valor até outro
# List cria um vetor
numeros_possiveis = list(range(1, 61))

# Random é utilizado para gera números aleatórios 
#random.sample gera valores únicos de umaa lista de possibilidades
numeros_sorteados = random.sample(numeros_possiveis, 6)
numeros_sorteados.sort()

#print("Escolhidos: ", apostas_jogador)
#print("Sortados", numeros_sorteados)

#Parte 3 - Comparar o resultado
lista_acertos = []

for aposta in apostas_jogador:
    if aposta in numeros_sorteados:
        lista_acertos.append(aposta)

print("\n\n - - - RESULTADOS - - - \n")
print(f"Sua aposta foi: {apostas_jogador}")
print(f"Os numeros sorteados: {numeros_sorteados}")
print(f"\n Você acertou XX numero(s)!")

#Se acertou 6 é SENA
#Se acertou 5 é QUINA
#Se acertou 4 é QUADRA
#Se não acertou nada - Tente outra vez!