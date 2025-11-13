termo = float(input("digite o valor inicial da progressao:"))
passo = float(input("digite a razao da programacao:"))
quantidade = int(input("digite a quantidade real de termos:"))
tipo = int(input("digite a letra N para P.A e J para P.G:"))
for i in range(quantidade):
    print(termo)
    if tipo == "N":
       termo += passo
    elif tipo == "J":
       termo *= passo