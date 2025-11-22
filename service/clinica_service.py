from model.paciente import Paciente


class ClinicaService: 
    def __init__(self):
        self.pacientes = []
        self._carregar_pacientes_mockados()
    
    def _carregar_pacientes_mockados(self):
        pacientes_mock = [
            ("João Silva", 45, "(11) 98765-4321"),
            ("Maria Santos", 32, "(11) 99876-5432"),
            ("Carlos Oliveira", 67, "(11) 97654-3210"),
            ("Ana Costa", 28, "(11) 96543-2109"),
            ("Pedro Pereira", 55, "(11) 95432-1098"),
            ("Lucia Ferreira", 41, "(11) 94321-0987"),
            ("Roberto Alves", 72, "(11) 93210-9876"),
            ("Fernanda Rocha", 25, "(11) 92109-8765"),
            ("Marcos Gomes", 38, "(11) 91098-7654"),
            ("Juliana Lima", 50, "(11) 90987-6543"),
        ]
        
        for nome, idade, telefone in pacientes_mock:
            novo_paciente = Paciente(nome, idade, telefone)
            self.pacientes.append(novo_paciente)
    
    def cadastrar_paciente(self, nome, idade, telefone):
        try:
            if not nome or len(nome.strip()) == 0:
                raise ValueError("Nome não pode estar vazio")
            
            if idade < 0 or idade > 150:
                raise ValueError("Idade deve estar entre 0 e 150 anos")
            
            if not telefone or len(telefone.strip()) == 0:
                raise ValueError("Telefone não pode estar vazio")
            novo_paciente = Paciente(nome.strip(), idade, telefone.strip())
            self.pacientes.append(novo_paciente)
            return True
        
        except ValueError as e:
            raise ValueError(f"Erro ao cadastrar paciente: {str(e)}")
    
    def listar_pacientes(self):
        return self.pacientes
    
    def buscar_paciente_por_nome(self, nome):
        nome_busca = nome.lower().strip()
        resultados = [p for p in self.pacientes if p.nome.lower() == nome_busca]
        return resultados
    
    def total_pacientes(self):
        return len(self.pacientes)
    
    def idade_media(self):
        if len(self.pacientes) == 0:
            return 0
        
        soma_idades = sum(p.idade for p in self.pacientes)
        return round(soma_idades / len(self.pacientes), 2)
    
    def paciente_mais_novo(self):
        if len(self.pacientes) == 0:
            return None
        
        return min(self.pacientes, key=lambda p: p.idade)
    
    def paciente_mais_velho(self):
        if len(self.pacientes) == 0:
            return None
        
        return max(self.pacientes, key=lambda p: p.idade)
