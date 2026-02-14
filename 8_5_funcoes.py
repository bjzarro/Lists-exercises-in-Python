print("Escreva zero para parar!")
escolha = int(input("Escreva um número :"))
lista = []

while escolha != 0:
    lista.append(escolha)
    escolha = int(input("Escreva um número :"))
momento = lista[0]+lista[-1]
segundo_momento = lista[3]+lista[-2]

lista.sort()
lista.reverse()
print("A lista de forma descendente: ", lista)
print("A média dos números é: ", sum(lista)/len(lista))
print("A soma do primeiro e último número é: ", momento)
print("A soma do quarto e do penúltimo número é: ", segundo_momento)
print("A média do segundo ao penúltimo número é: ", sum(lista[1:-2])/len(lista[1:-2]))
