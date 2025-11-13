soma_impares = float(0)

for numero in range(15, 46):
    if numero % 2 != 0:
        soma_impares += numero
print(f"valor total da soma dos numeros impares entre 15 e 45 e: {soma_impares}")