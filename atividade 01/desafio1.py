nome = input("isira o seu nome:")
num1 = float(input("isira a primeira nota:"))
num2 = float(input("isira a segunda nota:"))
media  = (num1 + num2) / 2
print(" a média é: ", media)
if media >= 7:
    print("o aluno esta aprovado!!!")
if media >= 5:
     print("o aluno esta em recuperação!!!")
else:
     print("o aluno esta reprovado!!!")