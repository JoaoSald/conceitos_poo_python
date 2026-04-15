#%%
"""
Quais são os pilares da POO ?
    -Primeiro pilar é o da Abstração;
    - Segundo pilar é Encapsulamento;
    - Terceiro pilar é Herença;
    - Quarto pilar é Polimorfismo; 

O que é Herança?
É um relacionamento entre itens gerais (ancestrais) e tipos mais específicos
(descendentes) desses itens, que gerdem atributos e métodos dos niveis superiores

Principal vantagem: Reutilização de código, organização hierárquica, faclidade de manutenção, extensabilidade, suporte a polimorfismo


pensar nas carcteristicas e compartamentos que os filhos herdam dos pais. 

O que é superclasse e subclasse ?
A subclasse herda coisas da superclasse. Generalização é uma herança do tipo "é um"

"""

class Pessoa:
    def __init__(self,nome = "", idade = 0):
        self.nome = nome 
        self.idade = idade

    def fazer_aniversario(self):
        self.idade += 1
    
class Aluno(Pessoa):
    def __init__(self, nome = "", idade = 0, curso="", turma=""):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"{self.nome} acabou de fazer matrícula")
       

class Professor(Pessoa):
    def __init__(self, nome = "", idade = 0, especializacao="", nivel=""):
        super().__init__(nome, idade)
        self.especializacao = especializacao
        self.nivel = nivel

    def dar_aula(self):
        print(f"{self.nome} Começou a dar aula")


class Funcionario(Pessoa):
    def __init__(self, nome = "", idade = 0, cargo="", setor=""):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"{self.nome} Acabou de bater ponto")

a1 = Aluno(nome="José", idade=17, curso="Informática", turma="T01")
a1.fazer_aniversario()
a1.fazer_matricula()
print(a1.__dict__)


p1 = Professor(nome="Samuel", idade=37, especializacao="Biologia", nivel="mestre")
p1.fazer_aniversario()
p1.dar_aula()
print(p1.__dict__)


f1 = Funcionario(nome="Carla", idade=39, cargo="Secretaria", setor="Secretaria")
f1.fazer_aniversario()
f1.bater_ponto()
print(f1.__dict__)