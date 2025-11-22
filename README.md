# 🏥 Sistema de Gerenciamento de Clínica

Um sistema completo de gerenciamento de pacientes desenvolvido em Python utilizando os princípios de Programação Orientada a Objetos (POO).

## 📋 Descrição

O Sistema de Gerenciamento de Clínica é uma aplicação desktop que permite cadastrar, gerenciar e consultar informações de pacientes de forma simples e intuitiva. O sistema oferece funcionalidades para calcular estatísticas importantes sobre os pacientes cadastrados.

## ✨ Funcionalidades

- ✅ **Cadastro de Pacientes** - Registre novos pacientes com nome, idade e telefone
- ✅ **Listagem de Pacientes** - Visualize todos os pacientes cadastrados
- ✅ **Busca por Nome** - Encontre pacientes pelo nome cadastrado
- ✅ **Estatísticas**:
  - Total de pacientes cadastrados
  - Idade média dos pacientes
  - Paciente mais novo
  - Paciente mais velho
- ✅ **Menu Interativo** - Interface amigável e fácil de usar
- ✅ **Loop Contínuo** - O programa continua em execução até o usuário sair
- ✅ **Tratamento de Erros** - Validação completa de entrada de dados

## 🏗️ Arquitetura do Projeto

O projeto segue a arquitetura MVC (Model-View-Controller) com separação de responsabilidades:

```
clinica/
├── main.py                          # Ponto de entrada da aplicação
│
├── model/                           # Camada de dados
│   ├── __init__.py
│   └── paciente.py                 # Classe Paciente
│
├── service/                         # Camada de lógica de negócio
│   ├── __init__.py
│   └── clinica_service.py           # Serviço de gerenciamento
│
└── controller/                      # Camada de controle
    ├── __init__.py
    └── clinica_controller.py        # Controlador de interação com usuário
```

## 📚 Componentes

### Model - `model/paciente.py`
Define a classe `Paciente` que representa um paciente da clínica com seus atributos:
- `nome`: Nome do paciente
- `idade`: Idade do paciente
- `telefone`: Telefone de contato

### Service - `service/clinica_service.py`
Implementa a classe `ClinicaService` com toda a lógica de negócio:
- Gerenciamento de lista de pacientes
- Cadastro de novos pacientes
- Busca por nome
- Cálculos de estatísticas (total, média, mínimo, máximo)
- Validação de dados de entrada

### Controller - `controller/clinica_controller.py`
Implementa a classe `ClinicaController` responsável pela interação com o usuário:
- Exibição do menu
- Coleta de dados do usuário
- Validação de entrada
- Exibição de resultados

### Main - `main.py`
Arquivo principal que inicializa e executa a aplicação.

## 🚀 Como Executar

### Pré-requisitos
- Python 3.7 ou superior instalado
- Windows, macOS ou Linux

### Passos para Execução

1. Navegue até o diretório do projeto:
```powershell
cd "c:\Users\User\OneDrive - Generation\clinica"
```

2. Execute o programa:
```powershell
python main.py
```

## 💻 Como Usar

Após iniciar o programa, um menu será exibido com as seguintes opções:

```
==================================================
SISTEMA DE GERENCIAMENTO DE CLÍNICA
==================================================
1. Cadastrar paciente
2. Listar pacientes
3. Buscar paciente
4. Ver estatísticas
5. Sair
==================================================
```

### Opção 1: Cadastrar Paciente
- Preencha nome, idade e telefone
- O sistema valida automaticamente os dados
- Pacientes duplicados são permitidos

### Opção 2: Listar Pacientes
- Exibe todos os pacientes cadastrados
- Mostra nome, idade e telefone de cada um

### Opção 3: Buscar Paciente
- Digite o nome do paciente a buscar
- Retorna os resultados encontrados

### Opção 4: Ver Estatísticas
- Exibe o total de pacientes
- Calcula a idade média
- Identifica o paciente mais novo
- Identifica o paciente mais velho

### Opção 5: Sair
- Encerra o programa

## 🛡️ Validações de Entrada

O sistema realiza validações automáticas:

| Campo | Validação |
|-------|-----------|
| **Nome** | Não pode estar vazio |
| **Idade** | Deve ser um número inteiro entre 0 e 150 anos |
| **Telefone** | Não pode estar vazio |

## 📊 Exemplos de Uso

### Cadastrando um paciente
```
Digite o nome do paciente: João Silva
Digite a idade do paciente: 45
Digite o telefone do paciente: (11) 98765-4321
✅ Paciente 'João Silva' cadastrado com sucesso!
```

### Buscando um paciente
```
Digite o nome do paciente a buscar: João Silva

✅ Encontrado(s) 1 paciente(s):
1. Nome: João Silva | Idade: 45 | Telefone: (11) 98765-4321
```

### Visualizando estatísticas
```
==================================================
ESTATÍSTICAS DA CLÍNICA
==================================================
Total de pacientes: 3
Idade média: 38.33 anos
Paciente mais novo: Ana Santos (25 anos)
Paciente mais velho: Carlos Oliveira (52 anos)
```

## 🎯 Conceitos de POO Utilizados

- **Classes**: Paciente, ClinicaService, ClinicaController
- **Encapsulamento**: Dados privados na classe Paciente
- **Métodos**: Separação de responsabilidades
- **Composição**: ClinicaController usa ClinicaService
- **Listas e Dicionários**: Armazenamento de dados

## 🔧 Estrutura de Dados

Os pacientes são armazenados em uma **lista** de objetos `Paciente`, permitindo:
- Acesso rápido aos dados
- Iteração fácil
- Conversão para dicionário quando necessário

## 📝 Tratamento de Erros

O programa trata os seguintes cenários:

- ❌ Entrada de dados inválida
- ❌ Valores de idade fora do intervalo
- ❌ Campos vazios
- ❌ Interrupção do programa (Ctrl+C)

## 🤝 Contribuições

Este é um projeto educacional. Sinta-se livre para modificar e melhorar conforme suas necessidades.

## 📄 Licença

Este projeto é fornecido como está, sem garantias. Use-o livremente para fins educacionais e comerciais.

## 👨‍💻 Autor

Desenvolvido como um projeto de aprendizado em Programação Orientada a Objetos com Python.

---

**Versão**: 1.0  
**Data**: Novembro de 2025  
**Status**: ✅ Completo e Funcional
