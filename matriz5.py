matriz = [[2,0,0,0,0],
          [0,0,0,0,0],
          [0,0,12,0,0],
          [0,0,11,0,0],
          [0,0,0,0,0]],
numero = int(input("digite o valor de numero"))
posicao_1 = "nao encontrado"
posicao_2 = "nao encontrado"
for i in range(len(matriz)):
    for j in range(len(matriz)):
        if matriz [1] [j] == numero:
            posicao_1 = i
            posicao_c = j
print(posicao_1, posicao_c)