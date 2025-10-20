class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")


class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)  # chama o construtor da classe pai
        self.matricula = matricula

    def exibir_dados(self):
        super().exibir_dados()  # chama o método da classe pai
        print(f"Matrícula: {self.matricula}")


class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina):
        super().__init__(nome, idade)
        self.disciplina = disciplina

    def exibir_dados(self):
        super().exibir_dados()
        print(f"Disciplina: {self.disciplina}")


# --- Criando objetos com entrada de dados ---
print("=== Cadastro de Aluno ===")
nome_aluno = input("Nome do aluno: ")
idade_aluno = int(input("Idade do aluno: "))
matricula_aluno = input("Matrícula do aluno: ")
aluno = Aluno(nome_aluno, idade_aluno, matricula_aluno)

print("\n=== Cadastro de Professor ===")
nome_prof = input("Nome do professor: ")
idade_prof = int(input("Idade do professor: "))
disciplina_prof = input("Disciplina do professor: ")
professor = Professor(nome_prof, idade_prof, disciplina_prof)

print("\n=== Dados Cadastrados ===")
print("\n--- Aluno ---")
aluno.exibir_dados()

print("\n--- Professor ---")
professor.exibir_dados()
