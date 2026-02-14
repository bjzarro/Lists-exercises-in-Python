numeros = [943, 916, 368, 551, 320, 910, 552, 199, 739, 183, 683, 575,
340, 694, 705, 73, 881, 807, 569, 833, 347, 508, 711, 877, 38, 625, 285,
792, 664, 240, 613, 5, 149, 493, 447, 547, 711, 716, 76, 675, 190, 689,
557, 917, 458, 691, 867, 758, 569, 933]

menor_numero = numeros[0]

for numero in numeros:
    if numero < menor_numero:
        menor_numero = numero
      # numero = menor_numero não funcionou

print(menor_numero)
