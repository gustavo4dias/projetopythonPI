num1 = int(input("Digite um número de 0 á 10: "))
erro = False #Cria a variavel fora do if para que possa ser utilzada depois

#verifica se o número está dentro do esperado
if num1 < 0:
    print("Erro! Informe um número maior ou igual a 0.")
    erro = True

if num1 > 10:
    print("Erro! Informe um número menor ou igual a 10.")
    erro = True

if erro:
    print("Valor inálido, nada pode ser realizado")
else:
    print("Parabens! Você sabe ler!")
    
    
    