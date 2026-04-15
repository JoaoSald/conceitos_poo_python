#%%
#-------Declaração de classes
"""
RESUMO:
Classe: é como um "molde" ou "modelo" para criar objetos.

Atributos: são as características/variáveis que o objeto possui (ex: nome, idade).

Métodos: são as ações/comportamentos que o objeto pode fazer (ex: aniversario, crescimento).

Objeto: é uma instância da classe, ou seja, algo criado a partir dela (ex: g3).

Método construtor (__init__): é um método especial chamado automaticamente
quando um objeto é criado. Ele serve para inicializar os atributos do objeto.
"""

class Gafanhoto:
    def __init__(self, nome = "", idade = 0, altura = 0.0, ganho_altura = 0.0): # Método construtor 
        """
        Docstring para __init__
        Essa classe cria um gafanhoto, que é uma pessoa que tem nome e idade
        
        :param self: Descrição
        :param nome: Descrição
        :param idade: Descrição
        :param altura: Descrição
        :param ganho_altura: Descrição
        """
        #Atributos de Instância
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.ganho_altura = ganho_altura

    #METODOS DE INSTANCIA
    def aniversario(self):
        self.idade += + 1

    def crescimento(self):
        self.altura += self.ganho_altura

    def __str__(self):
        return f"{self.nome} é gafanhoto e tem {self.idade} anos de idade. {self.nome} está com {self.altura} cm de altura"
    def __getstate__(self):
        return f"Estado: nome = {self.nome} ; idade = {self.idade}"

#-------Declaração de objetos
g3 = Gafanhoto(nome="João", idade=17, altura=160,  ganho_altura=6.5)
# print(Gafanhoto.__doc__)

g3.aniversario()
g3.crescimento()
print(g3)   # chama automaticamente __str__()
print(g3.__dict__) # mostra todos os atributos do objeto em formato de dicionário
print(g3.__getstate__())  # chama manualmente o método

# DUNDER METHODS (métodos especiais):
# São métodos com "__nome__" que o Python chama automaticamente
# em situações específicas.

#%%
print(int.__doc__) # Dunder Attribute
