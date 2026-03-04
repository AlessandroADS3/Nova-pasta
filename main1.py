class Aluno:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        return f"Aluno: {self.nome} - Matricula: {self.matricula}"
    def maiuscula(self):
        return f"Aluno: {self.nome.upper()}"
    
print("=== cadastro de aluno ===")
nome_digitado = input("digite a nome: ")
matricula_digitada = input('digite a matricula: ')
novo_aluno = Aluno(nome_digitado, matricula_digitada)
print('\nDados cadastrados com sucesso:')
print(novo_aluno.maiuscula())