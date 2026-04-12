# Programa de Pesquisa de Opinião - TudoWeb
# Coleta dados de satisfação de atendimento ao cliente

# Define o número de entrevistados (para produção: 50, para teste: 10)
num_entrevistados = 10

# Inicializa contadores para as opiniões EXCELENTE e RUIM
cont_excelente = 0
cont_ruim = 0

# Define se está em modo de teste (True usa dados pré-definidos, False solicita entrada manual)
test_mode = True

# Verifica se está em modo de teste
if test_mode:
    # Lista de tuplas com dados de teste: (nome, idade, opinião) para 10 entrevistados
    dados_teste = [
        ("João Silva", 25, 1),  # EXCELENTE
        ("Maria Santos", 30, 2),  # BOM
        ("Pedro Oliveira", 22, 3),  # RUIM
        ("Ana Costa", 28, 1),  # EXCELENTE
        ("Carlos Pereira", 35, 2),  # BOM
        ("Lucia Almeida", 27, 3),  # RUIM
        ("Fernando Lima", 40, 1),  # EXCELENTE
        ("Beatriz Rocha", 33, 2),  # BOM
        ("Roberto Nunes", 29, 3),  # RUIM
        ("Sofia Mendes", 26, 1),  # EXCELENTE
    ]
    
    # Loop para processar cada dado de teste
    for nome, idade, opiniao in dados_teste:
        # Exibe os dados do entrevistado atual
        print(f"Entrevistado: {nome}, Idade: {idade}, Opinião: {opiniao}")
        # Verifica se a opinião é EXCELENTE (1) e incrementa o contador
        if opiniao == 1:
            cont_excelente += 1
        # Verifica se a opinião é RUIM (3) e incrementa o contador
        elif opiniao == 3:
            cont_ruim += 1
else:
    # Se não estiver em modo de teste, executa o loop para entrada manual
    # Loop for para coletar dados de num_entrevistados
    for i in range(num_entrevistados):
        # Exibe o número do entrevistado atual
        print(f"\nEntrevistado {i+1}:")
        # Solicita o nome do entrevistado via entrada do usuário
        nome = input("Digite o nome: ")
        # Solicita a idade e converte para inteiro
        idade = int(input("Digite a idade: "))
        # Solicita a opinião e converte para inteiro
        opiniao = int(input("Digite a opinião (1: EXCELENTE, 2: BOM, 3: RUIM): "))
        
        # Estrutura de decisão para verificar a opinião
        # Se opinião for 1 (EXCELENTE), incrementa contador
        if opiniao == 1:
            cont_excelente += 1
        # Se opinião for 3 (RUIM), incrementa contador
        elif opiniao == 3:
            cont_ruim += 1
        # Opinião 2 (BOM) não é contada conforme solicitado

# Após o loop, exibe os resultados finais
print("\n--- RESULTADOS DA PESQUISA ---")
print(f"a) Quantidade de respostas 'EXCELENTE': {cont_excelente}")
print(f"b) Quantidade de respostas 'RUIM': {cont_ruim}")