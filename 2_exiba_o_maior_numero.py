numeros = [734, 965, 822, 341, 287, 542, 611, 194, 851, 514, 66, 56, 992,
36, 979, 208, 818, 821, 978, 86, 43, 969, 828, 175, 46, 892, 923, 912,
288, 547, 189, 193, 107, 542, 2, 503, 684, 597, 611, 83, 437, 228, 888,
316, 661, 946, 581, 114, 280, 607]

menor_numero = numeros[0]

for numero in numeros:
    if numero > menor_numero:
        menor_numero = numero
      # numero = menor_numero não funcionou

print(menor_numero)
