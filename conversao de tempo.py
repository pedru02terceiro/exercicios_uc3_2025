evento = int(input("informe em segundos o tempo do evento:"))

minutos = evento // 60
segundos = evento % 60

print(f"{minutos}:{segundos}")