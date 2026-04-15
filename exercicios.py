#%%
"""
Exercício 016
"""
class Funcionario:
    def __init__(self, nome = "", setor = "", cargo = ""):
        self.nome = nome 
        self.setor = setor 
        self.cargo = cargo

    def __str__(self):
        return (f"Eu sou o funcionario {self.nome} atuo no setor {self.setor} e sou {self.cargo}")


f1 = Funcionario(nome="João Saldanha", setor="Dados", cargo="Data Engineer II")

print(f1)

#%%
"""
Exercício 017
"""
class Produto:
    def __init__(self, nome, preco=0):
        self.nome = nome 
        self.preco = preco 
    
    def etiqueta(self):
        print(f" A etiqueta do produto tem nome = {self.nome} e preço R$ {self.preco}")


p1 = Produto(nome="calça", preco=299.00)
print(p1.etiqueta())


#%%
"""
Exercício 018

Consumo padrão 400g por pessoa = 0,4k
preco R$: 82,40/KG
"""
class Churrasco:
    def __init__(self, titulo,num_p = 0):
        self.titulo = titulo
        self.num_pessoas = num_p
    
    def analisar(self):
        conta = (self.num_pessoas * 0.4) * 82.40
        div = conta/self.num_pessoas
        return (f"O preço do churrasco deu {conta} e vai sair R${div} por pessoa")

chu1 = Churrasco(titulo="Churrasco dos amigos", num_p=3)
chu1.analisar()
