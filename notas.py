nota1 = float(input("qual foi sua nota do primeiro bimestre:"))
nota2 = float(input("qual foi sua nota do segundo bimestre:"))
nota3 = float(input("qual foi sua nota do terceiro bimestre:"))
nota4 = float(input("qual foi sua nota do quarto bimestre:"))  

media = (nota1+nota2+nota3+nota4)/4

if media >= 7.0:
    print("voce esta aprovado")
else:
    print("voce esta reprovado")
