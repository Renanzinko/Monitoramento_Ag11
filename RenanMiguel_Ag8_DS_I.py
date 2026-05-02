# Inicializando os contadores para cada categoria de avaliação
excelente = 0
ruim = 0
# Define quantos entrevistados serão consultados no loop
total_entrevistados = 10 # Alterado para 10 para o seu teste inicial, mude para 50 depois.

# Exibe cabeçalho da pesquisa na tela
print("--- Pesquisa de Satisfação TudoWeb ---")

# Executa o laço com base no número total de entrevistados
for i in range(total_entrevistados):
    # Mostra o número do entrevistado atual (começa em 1)
    print(f"\nEntrevistado nº {i + 1}:")
    
    # Recebe o nome do usuário via teclado
    nome = input("Digite seu nome: ")
    # Recebe a idade do usuário e converte para inteiro
    idade = int(input("Digite sua idade: "))
    
    # Mostra as opções de opinião para o usuário escolher
    print("Opinião sobre o atendimento:")
    print("1 - EXCELENTE | 2 - BOM | 3 - RUIM")
    opiniao = input("Sua resposta: ")

    # Avalia a resposta e atualiza o contador adequado
    if opiniao == "1":
        excelente += 1
    elif opiniao == "3":
        ruim += 1
    # Quando a resposta é "2" (BOM), não é contabilizada individualmente

# Exibição dos resultados finais da pesquisa
print("\n" + "="*30)
print("RESULTADO DA PESQUISA")
print(f"Quantidade de respostas EXCELENTE: {excelente}")
print(f"Quantidade de respostas RUIM: {ruim}")
print("="*30)