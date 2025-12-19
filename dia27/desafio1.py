from datetime import datetime

agora = datetime.now()

print("Hoje é:", agora.strftime("%d/%m/%Y"))
print("Hora atual:", agora.strftime("%H:%M"))
