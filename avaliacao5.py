vendas = [
    [1200, 1500, 1000], 
    [2100, 1900, 2500], 
    [900, 1400, 1100],  
]

venda_total_empresa = 0
venda_total_vendedor_b = 0

for i in range(len(vendas)):
    for j in range(len(vendas[i])):
        venda_total_empresa += vendas [i][j]
    if i == 1:
        venda_total_vendedor_b += vendas[i][j]
print(f"venda total da empresa: R${venda_total_empresa}")
print(f"venda total da empresa do vendedor b: R${venda_total_vendedor_b}")