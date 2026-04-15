#%%
"""
OBJETO:  Assim, um objeto é uma variável que além de guradar dados, pode executar funcionadades.
Em outras palavras, objetos são variáveis que, alem de guardados dados, podem fazer coisas com esses dados

QUALQUE COISA EM PYTHON É UM OBJETO 

CLASSES = ATRIBUTOS + METODOS

Método construtor def __init__(self):

"""\

#-------Declaração de classes
class Gafanhoto:
    def __init__(self): # Método construtor 
        #Atributos de Instância
        self.nome = ""
        self.idade = 0
        self.altura = 0.0
        self.ganho_altura = 0.0

    #METODOS DE INSTANCIA
    def aniversario(self):
        self.idade += + 1

    def crescimento(self):
        self.altura += self.ganho_altura

    def mensagem(self):
        return f"{self.nome} é gafanhoto e tem {self.idade} anos de idade. {self.nome} está com {self.altura} cm de altura"


#-------Declaração de objetos
# g1 = Gafanhoto()
# g1.nome = "maria"
# g1.idade = 17
# g1.aniversario()
# print(g1.mensagem())



# g2 = Gafanhoto()
# g2.nome = "Mauro"
# g2.idade = 53
# g2.aniversario()
# print(g2.mensagem())

g3 = Gafanhoto()
g3.nome = "João"
g3.idade = 26
g3.aniversario()
g3.altura = 160
g3.ganho_altura = 6.5
g3.crescimento()
print(g3.mensagem())



