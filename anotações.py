lista = [0,1,2,3,4]
lista.append(x) -> adiciona um conteúdo no final da lista
lista.insert(70, 1) -> adiciona um conteúdo na posição desejada (1)
del lista[0] -> deleta o conteúdo cujo índice é o que vc escreveu em colchetes
lista.pop(x) -> deleta o item desejado e mostra automaticamente qual conteúdo foi apagado
lista.remove(x) -> sendo x = ("conteúdo"), este remove pelo conteúdo, sem necessidade de escrever o índice.

lista.sort() -> ordena a lista de forma ascendente, mudando-a permanentemente
lista.sorted() -> mesma coisa que sort, porém criando outra lista
lista.reverse() -> só inverte a lista

min(lista) -> retorna o menor número da lista
max(lista) -> retorna o maior número da lista
sum(lista) -> soma todos os elementos da lista
len(lista) -> retorna o tamanho da lista

slice = lista[start:stop] -> start é o índice de início, stop é o índice de parada (exclusivo)
lista[start:stop:step] -> mesma coisa porém step é o salto.
