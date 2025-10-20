# Crie um sistema simples para uma escola. Você terá uma classe "pai" -> Pessoa e duas classes "filhas" -> Aluno e Professor.

#Classe Pessoa (Pai): Atributos: nome e idade. Método: exibir_dados(), que imprime o nome e a idade.

class Pessoa: # classe Pai
    def __init__(self, nome, idade): # atributos nome e idade
        self.nome = nome
        self.idade = idade

    def exibir_dados(self): # método para exibir dados
        print(f"Nome: {self.nome}") 
        print(f"Idade: {self.idade}")


# Classe Aluno (Filha): Atributos: matricula. Método: exibir_dados(), que deve reutilizar o método da classe pai e adicionar a matrícula.

class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula): # atributos nome, idade e matricula
        super().__init__(nome, idade)  # reutiliza o construtor da classe Pai com super()
        self.matricula = matricula # atributo matricula

    def exibir_dados(self): # método para exibir dados
        super().exibir_dados()  # chama o método da classe Pai
        print(f"Matrícula: {self.matricula}")


# Classe Professor (Filha de Pessoa): Atributos: disciplina. Método: exibir_dados(), que deve reutilizar o método da classe pai e adicionar a matrícula.

class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina): # atributos nome, idade e disciplina
        super().__init__(nome, idade)  # reutiliza o construtor da classe Pai
        self.disciplina = disciplina # atributo disciplina

    def exibir_dados(self): # método para exibir dados
        super().exibir_dados()  # chama o método da classe Pai
        print(f"Disciplina: {self.disciplina}")


# --- Testando o sistema ---
aluno1 = Aluno("Maria", 16, "A123")
professor1 = Professor("João", 40, "Matemática")

print("=== Dados do Aluno ===")
aluno1.exibir_dados()

print("\n=== Dados do Professor ===")
professor1.exibir_dados()
