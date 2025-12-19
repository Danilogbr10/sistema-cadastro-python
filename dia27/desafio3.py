from datetime import datetime, date

data = input("Digite uma data futura (dd/mm/aaaa): ")

futura = datetime.strptime(data, "%d/%m/%Y").date()
hoje = date.today()

dias = (futura - hoje).days

print("Faltam", dias, "dias")
