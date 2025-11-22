from service.clinica_service import ClinicaService


class ClinicaController:
    def __init__(self):
        self.service = ClinicaService()
    
    def cadastrar_paciente(self):
        print("\n" + "="*50)
        print("CADASTRO DE PACIENTE")
        print("="*50)
        
        try:
            nome = input("Digite o nome do paciente: ").strip()
            if not nome:
                print("❌ Erro: Nome não pode estar vazio!")
                return
            
            while True:
                try:
                    idade = int(input("Digite a idade do paciente: "))
                    if idade < 0 or idade > 150:
                        print("❌ Erro: Idade deve estar entre 0 e 150 anos!")
                        continue
                    break
                except ValueError:
                    print("❌ Erro: Idade deve ser um número inteiro!")
            
            telefone = input("Digite o telefone do paciente: ").strip()
            if not telefone:
                print("❌ Erro: Telefone não pode estar vazio!")
                return
            
            self.service.cadastrar_paciente(nome, idade, telefone)
            print(f"✅ Paciente '{nome}' cadastrado com sucesso!")
        
        except ValueError as e:
            print(f"❌ Erro: {str(e)}")
        except Exception as e:
            print(f"❌ Erro inesperado: {str(e)}")
    
    def listar_pacientes(self):
        print("\n" + "="*50)
        print("LISTAGEM DE PACIENTES")
        print("="*50)
        
        pacientes = self.service.listar_pacientes()
        
        if len(pacientes) == 0:
            print("Nenhum paciente cadastrado.")
            return
        
        for i, paciente in enumerate(pacientes, 1):
            print(f"{i}. {paciente}")
    
    def buscar_paciente(self):
        print("\n" + "="*50)
        print("BUSCAR PACIENTE")
        print("="*50)
        
        nome = input("Digite o nome do paciente a buscar: ").strip()
        
        if not nome:
            print("❌ Erro: Nome não pode estar vazio!")
            return
        
        resultados = self.service.buscar_paciente_por_nome(nome)
        
        if len(resultados) == 0:
            print(f"❌ Nenhum paciente encontrado com o nome '{nome}'")
            return
        
        print(f"\n✅ Encontrado(s) {len(resultados)} paciente(s):")
        for i, paciente in enumerate(resultados, 1):
            print(f"{i}. {paciente}")
    
    def exibir_estatisticas(self):
        print("\n" + "="*50)
        print("ESTATÍSTICAS DA CLÍNICA")
        print("="*50)
        
        total = self.service.total_pacientes()
        
        if total == 0:
            print("Nenhum paciente cadastrado para exibir estatísticas.")
            return
        
        idade_media = self.service.idade_media()
        paciente_novo = self.service.paciente_mais_novo()
        paciente_velho = self.service.paciente_mais_velho()
        
        print(f"Total de pacientes: {total}")
        print(f"Idade média: {idade_media} anos")
        print(f"Paciente mais novo: {paciente_novo.nome} ({paciente_novo.idade} anos)")
        print(f"Paciente mais velho: {paciente_velho.nome} ({paciente_velho.idade} anos)")
    
    def exibir_menu(self):
        print("\n" + "="*50)
        print("SISTEMA DE GERENCIAMENTO DE CLÍNICA")
        print("="*50)
        print("1. Cadastrar paciente")
        print("2. Listar pacientes")
        print("3. Buscar paciente")
        print("4. Ver estatísticas")
        print("5. Sair")
        print("="*50)
    
    def executar(self):
        while True:
            self.exibir_menu()
            opcao = input("Digite a opção desejada: ").strip()
            
            if opcao == "1":
                self.cadastrar_paciente()
            elif opcao == "2":
                self.listar_pacientes()
            elif opcao == "3":
                self.buscar_paciente()
            elif opcao == "4":
                self.exibir_estatisticas()
            elif opcao == "5":
                print("\n👋 Encerrando o programa. Até logo!")
                break
            else:
                print("❌ Opção inválida! Digite um número de 1 a 5.")
