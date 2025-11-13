nota = float(input("digite uma nota:"))
soma= nota
conta_notas = 1
while nota >0:
    nota = float(input("digite o valor da nota:"))
    while nota>10:
        print("nota invalida.")
        nota = float(input("digite uma nota:"))
if nota>0:
        soma += nota
        conta_notas += 1
media = soma/conta_notas
print(f"a soma das notas e {soma}")