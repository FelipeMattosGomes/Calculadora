historico = []

import os

def pedir_numeros():
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
        return numero1, numero2

def limpar():
      os.system("cls")

def soma(a,b):
        return a + b 

def subtração(a,b):
        return a - b

def multiplicação(a,b):
        return a * b

def divisão(a,b):
        return a / b

print("Iniciando calculadora...")

while True:

    limpar()

    print("=" * 30)
    print("     CALCULADORA")
    print("=" * 30)

    print("\n1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")
    print("6 - Histórico")

    opcao = int(input("Escolha a operação: "))

    if opcao == 1:
        numero1, numero2 = pedir_numeros()
        resultado = soma(numero1, numero2)
        historico.append(f"{numero1} + {numero2} = {resultado}")
        print("-" * 30)
        print(f"Resultado: {resultado}")
        print("-" * 30)

        input("Pressione ENTER para continuar...")

    elif opcao == 2:
        numero1, numero2 = pedir_numeros()
        resultado = subtração(numero1, numero2)
        historico.append(f"{numero1} - {numero2} = {resultado}")
        print("-" * 30)
        print(f"Resultado: {resultado}")
        print("-" * 30)

        input("Pressione ENTER para continuar...")

    elif opcao == 3:
        numero1, numero2 = pedir_numeros()
        resultado = multiplicação(numero1, numero2)
        historico.append(f"{numero1} * {numero2} = {resultado}")
        print("-" * 30)
        print(f"Resultado: {resultado}")
        print("-" * 30)

        input("Pressione ENTER para continuar...")

    elif opcao == 4:
        numero1, numero2 = pedir_numeros()

        if numero2 == 0:
             print("Não existe divisão por zero")
             continue

        resultado = divisão(numero1, numero2)
        historico.append(f"{numero1} / {numero2} = {resultado}")
        print("-" * 30)
        print(f"Resultado: {resultado}")
        print("-" * 30)

        input("Pressione ENTER para continuar...")

    elif opcao == 5:
        print("Encerrando calculadora...")
        os.system('cls' if os.name == "nt" else "clear")
        break

    elif opcao == 6:
        print("\n==== HISTÓRICO ====")

        for item in historico:
            print(item)
        print("-" * 30)

        input("Pressione ENTER para continuar...")
    

    else:
        print("opção inválida")

        input("Pressione ENTER para continuar...")

