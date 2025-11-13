n = int(input("digite um numero pra fazer o fatorial:"))
soma = n
while n != 0:
    soma+= n*(n-1)
    n-= 1
print(soma) 