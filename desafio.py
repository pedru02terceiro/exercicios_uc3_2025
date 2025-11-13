import random 
matriz = [[0,0,0,0,0],
          [0,0,0,0,0],
          [0,0,0,0,0],
          [0,0,0,0,0],
          [0,0,0,0,0],]
for i in range(len(matriz)):
    for j in range(len(matriz)):
        valor = random.randrange(0,99)
        matriz[i][j] = valor 
print(matriz)


lista_dos_numeros_repetidos = [matriz]
for i in range(len(matriz)):
    for j in range(len(matriz)):
        