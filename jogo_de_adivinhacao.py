import random

numero = random.randint(1,20)
palpite = int(input("Escolha um número entre 1 a 20: "))
dificuldade = "Fácil" if abs(palpite - numero) <= 1 else "Médio" if abs(palpite - numero) <= 3 else "Difícil"
print(f"Nível de dificuldade {dificuldade}")
print("O número é:", numero)