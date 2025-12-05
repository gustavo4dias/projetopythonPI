escolha = 10

while escolha  != 0:
    print ("MENU DO SISTEMA")
    print ("Escolha um número")
    print ("   1. Calcular dois números")
    print ("   2. Saber sobre o tempo")
    print ("   3. Encerrar o programa")
    escolha = int(input("Digite o número desejado: "))

    if escolha == 3:
        escolha = 0
        print("Obrigado! Até mais! Adeus! Boa viagem!")
    elif escolha < 1 or escolha > 3:
        print("Opção inválida! Escolha uma opção disponível.")
        escolha = 10
    elif escolha == 1:
            num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    operacao = input("Escolha uma operação matemática ( +, -, *, /):")

    if operacao == "+":
        resultado = num1 + num2
        print(f"O resultado da conta {num1}+{num2}={resultado}")
    elif operacao == "-":
        resultado = num1 + num2
        print(f"O resultado da conta {num1}-{num2}={resultado}")
    elif operacao == "*":
        resultado = num1 * num2
        print(f"O resultado da conta {num1}*{num2}={resultado}")
    elif operacao == "/":
        if num2 == 0:
            print("Não é possivl dividir por 0!")
        else:
            resultado = num1 / num2
            print(f"O resultado da conta {num1}/{num2}={resultado}")
        else:
        print("Opção inválida!")
        print("Eu devia saber calcular . . . ")
    elif escolha == 2 :
        tempo = input("Como está o céu?")
        print("O céu está:", tempo) 
    else:
        print("Algo deu errado . . . ")
        
