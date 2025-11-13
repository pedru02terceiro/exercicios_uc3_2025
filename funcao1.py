senha=str(input("digite sua senha"))
def confsenha(senha):
    while senha!= "senac123":
        print("senha incorreta")
    if senha== "senac123" :
        print("senha correta")
print(confsenha(senha))