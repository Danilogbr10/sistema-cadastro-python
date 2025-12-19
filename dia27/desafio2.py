from datetime import datetime, date

nasc = input("Data de nascimento (dd/mm/aaaa): ")

data_nasc = datetime.strptime(nasc, "%d/%m/%Y").date()
hoje = date.today()

idade = hoje.year - data_nasc.year

if (hoje.month, hoje.day) < (data_nasc.month, data_nasc.day):
    idade -= 1

print("Idade:", idade)
