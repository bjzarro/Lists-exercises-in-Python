print("Escreva zero para parar!")
escolha = int(input("Escreva um número :"))
lista = []

while escolha != 0:
    lista.append(escolha)
    escolha = int(input("Escreva um número :"))

for numero in lista:
    if numero % 2 == 0:
        lista.remove(numero)

print(lista)