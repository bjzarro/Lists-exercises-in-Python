import random

length = int(input("Diga qual deve ser o tamanho da lista de 1 a 100: "))
lista = []

for i in range(1,length+1):
    i = random.randint(1,100)
    lista.append(i)
print("A sua lista gerada é: ", lista)
print("O menor número da lista é: ", min(lista))
print("O maior número da lista é: ", max(lista))
print("A média dos 3 primeiros números da lista é: ", ((lista[0]+lista[1]+lista[2])/3))
print("A média dos 2 últimos números da lista é: ", ((lista[-1]+lista[-2])/2))

par = 1
impar = 1
for i in lista:
    if i % 2 == 0:
        i = par
    else:
        i = impar
print("A soma de todos os números pares é: ", sum(lista))

