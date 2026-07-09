import random

saldo = 100

while True:
    print("-"*10, "BET DO TIGRINHO", "-"*10, "\n")
    print(f"Seu saldo = R$:{saldo},00", "\n")
    aposta = input("Digite sua aposta: ")
    
    if not aposta or int(aposta) < 1:
        break
    
    if int(aposta) > saldo:
        print("Saldo insuficiente")
        break
    
    palpite = input("Digite seu palpite: ")
    
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)

    
    resultado = dado1 + dado2
    
    if resultado == int(palpite):
        ganho = int(aposta) * 5
        saldo = saldo + ganho
        
    else:
        perda = saldo - int(aposta)
        saldo = perda
    
    print(f"Seu palpite: {palpite}")
    print(f"Resultado: {resultado}")
    print(f"Saldo: {saldo}")
    