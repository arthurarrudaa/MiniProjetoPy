# for numero in range(1,4):
#    a = float(input("digite sua idade: "))
#    b = float(input("digite seu cpf: "))
#    print("idade: ", a, " e ", " cpf: ",b)
from encodings import normalize_encoding

#for hora in range(8, 25, 8):
#    print(hora)
#ticket= int(input("Digite o número de tickets: "))
#for i in range(1, ticket+1):
#    print(f"Ticket {i} pronto para triagem!")

#for notaAluno in range(1,4):
#    nome = input("Digite nome do aluno: ")
#    nota1 = float(input("Digite primeira nota: "))
#    nota2 = float(input("Digite segunda nota: "))
#    media =  (nota1 + nota2) / 2
#    if media >=6:
#        print("\nVocê foi aprovado!!!")
#    elif media >=4:
#        print("Você está em recuperação")
#    else:
#        print("Você foi reprovado\n")
#    print("---------------------------")

severidade = int(input("Digite a severidade (1,2,3): "))
while severidade < 1 or severidade > 3:
    print("Valor inválido!")
    break
severidade = int(input("Digite a severidade (1,2,3): "))
print("Severidade registrada com sucesso!")
