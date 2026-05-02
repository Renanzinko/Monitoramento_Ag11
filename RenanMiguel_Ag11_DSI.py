import colorama
from colorama import Fore, Style

# Inicializa o colorama
colorama.init()

def exibir_status_reservatorio(nivel):
    """
    Função responsável por definir a cor e a mensagem
    conforme o nível informado (1 a 5).
    """
    if nivel == 1:
        print(Fore.RED + "Nível 1: Muito baixo (crítico)")
    elif nivel == 2:
        print(Fore.YELLOW + "Nível 2: Baixo")
    elif nivel == 3:
        print(Fore.GREEN + "Nível 3: Médio")
    elif nivel == 4:
        print(Fore.CYAN + "Nível 4: Alto")
    elif nivel == 5:
        print(Fore.BLUE + "Nível 5: Muito alto (alerta)")
    else:
        print(Fore.WHITE + "Nível inválido")
    
    # Restaura o estilo padrão
    print(Style.RESET_ALL)

def simular_sistema():
    # Lista para armazenar os níveis
    niveis_simulacao = [1, 2, 3, 4, 5]
    
    print("--- SISTEMA DE MONITORAMENTO DE RESERVATÓRIO ---")
    print("Verificando níveis atuais...\n")
    
    for n in niveis_simulacao:
        exibir_status_reservatorio(n)

if __name__ == "__main__":
    simular_sistema()
