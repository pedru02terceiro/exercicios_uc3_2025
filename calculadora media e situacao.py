nota1 = float(input("qual sua nota?"))
nota2 = float(input("qual sua segunda nota?"))
media = (nota1+nota2)/2
if media >= 7.0: print("voce foi aprovado!")
elif media <= 6.9 and media >= 5.0: print("voce esta de recuperacao.")
else: print("voce foi reprovado.")
