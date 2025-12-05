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