import os
def add(reg):
    return reg + 1

def sub(reg):
    return reg -1 if reg > 0 else reg

def zero(reg):
    return reg == 0

# FALTA PRINTAR A CADA INSTRUCAO + REGISTRADORES A B C D (acho)
def realizar_operacao(macro, a, b=0):
    registradores = {
        "A": a,
        "B": b,
        "C": 0,
        "D": 0,
        "E": 0,
        "F": 0,
        "G": 0,
        "H": 0
    }
    linha_atual = 1
    while linha_atual != 0:
        instrucao = macro[linha_atual - 1]
        reg = instrucao[2]
        if instrucao[1] == "ADD":
            registradores[reg] = add(registradores[reg])
            linha_atual = int(instrucao[3])
        elif instrucao[1] == "SUB":
            registradores[reg] = sub(registradores[reg])
            linha_atual = int(instrucao[3])
        elif instrucao[1] == "ZER":
            if zero(registradores[reg]):
                linha_atual = int(instrucao[3])
            else:
                linha_atual = int(instrucao[4])
    
    return registradores

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu(macros):
    # Dicionário organizando as opções de macros: nome, descrição, qtd_parametros
    operacoes = {
        "1":  ("SOMA", "A := A + B", 2),
        "2":  ("MULTIPLICAÇÃO", "A := A * B", 2),
        "3":  ("FATORIAL", "A := A!", 1),
        "4":  ("MENOR QUE", "A < B", 2),
        "5":  ("DIV. INTEIRA É ZERO", "A // B == 0", 2),
        "6":  ("NÚMERO PRIMO", "A é primo", 1),
        "7":  ("POTÊNCIA", "C := A^B", 2),
        "8":  ("FIBONACCI", "A := fib(A)", 1),
        "9":  ("DIV. COM RESTO", "C := A//B, D := A%B", 2),
        "10": ("MDC", "C := mdc(A, B)", 2),
        "11": ("COEF. BINOMIAL", "C := binomial(A, B)", 2),
        "0":  ("SAIR", "Encerrar a máquina", 0)
    }

    while True:
        limpar_tela()
        # Imprimindo Menu Formatado
        print("╔══════════════════════════════════════════════════════╗")
        print("║                    MÁQUINA NORMA                     ║")
        print("╠══════════════════════════════════════════════════════╣")
        print("║ OPERAÇÕES DISPONÍVEIS:                               ║")
        print("║                                                      ║")
        
        
        for key, (nome, desc, _) in operacoes.items():
            if key != "0":
                print(f"║  [{key.rjust(2)}] {nome.ljust(22)}  ➜ {desc.ljust(21)}║")
        
        print("║                                                      ║")
        print(f"║  [ 0] {operacoes['0'][0].ljust(22)}  ➜ {operacoes['0'][1].ljust(21)}║")
        print("╚══════════════════════════════════════════════════════╝")
        
        # Solicitando operação
        op = input("\n> Digite a operação desejada: ").strip()

        if op == "0":
            print("\n...Encerrando a Máquina Norma.\n")
            break
            
        if op not in operacoes:
            input("\nOperação inválida! Pressione Enter para tentar novamente...")
            continue

        # Solicitando os parâmetros necessários
        nome_op, desc_op, qtd_params = operacoes[op]
        print(f"\n--- {nome_op} - {desc_op} ---")
        
        try:
            a = int(input("> Digite o valor de A: "))
            b = 0
            if qtd_params == 2:
                b = int(input("> Digite o valor de B: "))
            
            if a < 0 or (qtd_params == 2 and b < 0):
                input("\nOs valores devem ser não negativos. Pressione Enter para voltar...")
                continue
        except ValueError:
            input("\nEntrada inválida. Digite apenas números inteiros. Pressione Enter...")
            continue
            
        # Realizando Macro
        regs = realizar_operacao(macros[int(op) - 1], a, b)
        
        # Resultado dos registradores
        print("\n" + "═" * 56)
        print(" " * 22 + "RESULTADOS")
        print("═" * 56)
        print(f"  [A] = {str(regs['A']).ljust(8)} [B] = {str(regs['B']).ljust(8)} [C] = {str(regs['C']).ljust(8)} [D] = {str(regs['D']).ljust(8)}")
        print(f"  [E] = {str(regs['E']).ljust(8)} [F] = {str(regs['F']).ljust(8)} [G] = {str(regs['G']).ljust(8)} [H] = {str(regs['H']).ljust(8)}")
        print("═" * 56)

        input("\nPressione Enter para continuar...")

def run():
    macros = []
    # Carregando as macros dos arquivos
    for i in range(1, 12):
        try:
            with open(f"macros/macro{i}.txt", "r") as arq:
                print(f"Carregando macro {i}...")
                macrotemp = []
                for line in arq:
                    print(f"Processando linha: {line.strip()}")
                    # AO INVÉS DE ADICIONAR A LINHA COMO UMA ARRAY
                    # FAZER ELA COMO DICIONARIO
                    # {"linha": 1, "instrucao": "ADD", "registrador": "A", "proximo": 2}
                    # {"linha": 2, "instrucao": "ZER", "registrador": "B", "proximo": 4, "proximo_falso": 3}
                    # FAZER CLASSE ?
                    macrotemp.append(line.split())
                print(f"Macro {i} carregada: {macrotemp}")
                macros.append(macrotemp)
        except FileNotFoundError:
            print(f"Arquivo macro{i}.txt não encontrado.")
            continue
    menu(macros)
        

if __name__ == "__main__":
    run()