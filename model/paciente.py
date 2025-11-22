class Paciente:
    def __init__(self, nome, idade, telefone):
        self.nome = nome
        self.idade = idade
        self.telefone = telefone
    
    def __str__(self):
        return f"Nome: {self.nome} | Idade: {self.idade} | Telefone: {self.telefone}"
    
    def __repr__(self):
        return f"Paciente('{self.nome}', {self.idade}, '{self.telefone}')"
    
    def to_dict(self):
        return {
            'nome': self.nome,
            'idade': self.idade,
            'telefone': self.telefone
        }
