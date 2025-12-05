num1 = int(input("Digite um numero de 0 a 10 "))

erro = False
if num1 < 0 or num1 > 10:
    print("ERRO: Informe um numero maior que 0 e menor que 10!")
else:
    print("Parabéns! Você sabe ler!")

    nota = float(input("Digite a nota do aluno:\n"))
    frequencia = int(input("Digite a porcentagem de frequência do sem o %").replace('%', ''))

if frequencia < 75:
    print("Aluno REPROVADO!")

elif nota < 6 and frequencia > 75:
    print("Aluno reprovado porém com condição especial de estudos!")
elif nota == 10:
    print("Aluno APROVADO, este é um GÊNIO!") 
else:
    print("Aluno APROVADO!")  
