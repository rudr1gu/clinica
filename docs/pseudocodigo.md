INÍCIO

    // Declaração da fila
    CRIAR FILA pacientes

    // Inserção dos pacientes
    ESCREVER "Informe o nome do primeiro paciente:"
    LER nome1
    ESCREVER "Informe o CPF do primeiro paciente:"
    LER cpf1
    ENFILEIRAR (nome1, cpf1) NA pacientes

    ESCREVER "Informe o nome do segundo paciente:"
    LER nome2
    ESCREVER "Informe o CPF do segundo paciente:"
    LER cpf2
    ENFILEIRAR (nome2, cpf2) NA pacientes

    ESCREVER "Informe o nome do terceiro paciente:"
    LER nome3
    ESCREVER "Informe o CPF do terceiro paciente:"
    LER cpf3
    ENFILEIRAR (nome3, cpf3) NA pacientes

    // Remoção do primeiro paciente
    ESCREVER "Chamando o próximo paciente para atendimento..."
    REMOVER paciente_atendido DA pacientes

    ESCREVER "Paciente em atendimento:"
    ESCREVER paciente_atendido

    // Exibir fila restante
    ESCREVER "Pacientes ainda aguardando na fila:"
    PARA CADA elemento EM pacientes FAÇA
        ESCREVER elemento
    FIM PARA

FIM