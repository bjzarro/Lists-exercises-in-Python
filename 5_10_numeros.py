numeros = [
    int(input("Digite o primeiro número: ")),
    int(input("Digite o segundo número: ")),
    int(input("Digite o terceiro número: ")),
    int(input("Digite o quarto número: ")),
    int(input("Digite o quinto número: ")),
    int(input("Digite o sexto número: ")),
    int(input("Digite o sétimo número: ")),
    int(input("Digite o oitavo número: ")),
    int(input("Digite o nono número: ")),
    int(input("Digite o décimo número: "))
]

print("O maior número é: ", max(numeros))
print("O menor número é: ", min(numeros))
print("A soma de todos os números é: ", sum(numeros))
print("A média de todos os valores é: ", (sum(numeros)/len(numeros)))
