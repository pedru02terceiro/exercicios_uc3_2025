soma=int(input("digite um numero:"))
acumulador=0
def somaate0 (soma):
    acumulador=0
    while soma!=0:
        acumulador+=soma
        print(acumulador)
        soma=int(input("digite um numero:"))

print(somaate0(soma))