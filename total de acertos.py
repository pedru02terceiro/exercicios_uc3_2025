respostas_aluno = ["a","c","b","d","a"]
gabarito_aluno = ["a","d","b","d","c"]
acerto=0
erro=0
for i in range(len(respostas_aluno)):
    if respostas_aluno[i] == gabarito_aluno[i] :
        acerto = acerto+1
    else : erro = erro+1

print("o numero de acerto e:", acerto)
print("o numero de erros e:", erro)