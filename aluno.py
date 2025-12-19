# aluno.py
class Aluno:
    def __init__(self, nome, nota=0.0):
        self.nome = nome
        self.__nota = 0.0
        self.set_nota(nota)

    def set_nota(self, valor):
        if 0.0 <= valor <= 10.0:
            self.__nota = float(valor)
            return True
        else:
            # opção: lançar erro, aqui retornamos False e não alteramos
            return False

    def get_nota(self):
        return self.__nota

    def status(self):
        return "Aprovado" if self.__nota >= 6.0 else "Reprovado"
