import emoji
import math
import random
from datetime import datetime
from ferramentas import e_par, calcular_media
from validacoes import pedir_inteiro
import time



# print(math.sqrt(25))
# print(math.pi)
# print(math.floor(7.8))
# print(math.ceil(7.2))

# def area(raio):
#     return math.pi * raio ** 2

# def perimetro(raio):
#     return 2 * math.pi * raio

# raio = float(input("Raio do círculo: "))
# print(f"Área: {area(raio):.2f}")
# print(f"Perímetro: {perimetro(raio):.2f}")

# nomes = ["Ana", "Bruno", "Carla", "Diego"]

# print(random.choice(nomes))   

# random.shuffle(nomes)         
# print(nomes)

# jogo = random.sample(range(1, 61), 6)
# jogo.sort()
# print(f"Seus números: {jogo}")



# agora = datetime.now()

# print(agora)
# print(agora.year)
# print(agora.month)
# print(agora.day)
# print(agora.hour)

# agora = datetime.now()

# print(agora.strftime("%d/%m/%Y"))
# print(agora.strftime("%H:%M"))
# print(agora.strftime("%d/%m/%Y às %H:%M"))

# data_nasc = input("Digite seu ano de nascimento: ")

# anos = datetime.now().year - int(data_nasc)

# print(f"Voce faz {anos}")



# print(f"8 é par? {e_par(7)}")
# print(f"Média: {calcular_media([8, 7, 7.5])}")



# idade = pedir_inteiro("Idade: ")
# print(f"Idade registrada: {idade}")



# print("Preparando o foguete...")
# for i in range(5, 0, -1):
#     print(i)
#     time.sleep(1)

# print("Decolar! 🚀")



print(emoji.emojize("Python é :thumbs_up:"))
print(emoji.emojize("Formatura chegando :graduation_cap:"))