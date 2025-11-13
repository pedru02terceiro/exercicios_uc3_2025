nivel_acesso = str(input("digite seu nivel de acesso:"))
pontuacao = str(input("digite seu nivel de acesso:"))

if (nivel_acesso == "administrador" or nivel_acesso == "usuario premium") and pontuacao > 750:
    print("acesso liberado: bem vindo(a)!")
elif (nivel_acesso == "administrador" or nivel_acesso == "usuario premium") and pontuacao <= 750:
    print("açesso negado: pontuacao insuficiente")
else:
    print("acesso negado: nivel de acesso nao autorizado.")