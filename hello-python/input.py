#no pyhon temos o terminal com input("mensagem ao usuario")
#O resultado deve ser guardado em uma variavel
#input() sempre retorna str
retorno = input("Digite algo: ")
print(type(retorno))
print("Você digitou:\n"+ retorno)

num1 = float(input("Digite um número: "))
num2 = float(input("Digite um segundo número: "))

soma = num1 + num2
print("soma: ", soma)

sub = num1 - num2
print("Subtração: ", sub)


