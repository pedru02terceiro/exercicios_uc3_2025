temperaturas= [28.5,30.1,26.9,31.8,27.5,29.3,32.0,25.8] 
dias_acima_media = 0 
for temp in temperaturas :
    if temp > 29.0:
        dias_acima_media += 1 
print(f"total de dias que tiveram a temperatura acima de 29.0: {dias_acima_media} dias")