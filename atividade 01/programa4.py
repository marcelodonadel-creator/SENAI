contador = 1
soma_notas = 0
while contador <= 4:
    nota = float(input(f"digite a nota do {contador} bimestre:"))
    if soma_notas < 0 or soma_notas > 10:
        print("nota invalida. a nota deve estra entre 0 e 10:")
        
    contador += 1 
    soma_notas += nota

media = soma_notas / 4
print("a media das notas é: ", media)

if media >= 7:
    print("o aluno esta aprovado!!!")
if media >= 5:
     print("o aluno esta em recuperação!!!")
else:
     print("o aluno esta reprovado!!!")
