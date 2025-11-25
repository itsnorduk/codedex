#variaveis
qh=0
vh=0
dp=0
sb=0
sl=0

#processo
print(f"Calcule o salário de seus funcionários.")
print()
nome=input("Digite seu nome: ")
qh=float(input("Digite a quantidade de horas trabalhadas no mês: "))
vh=float(input("Digite o valor da hora trabalhada: "))
dp=float(input("Digite a quantidade de dependentes: "))

sb=(qh*vh)+(dp*50.00)

if sb < 1320.00:
    sl=sb-(sb*0.075)
    print(f"Funcionário: {nome}")
    print(f"Salário bruto: {sb}")
    print(f"O valor de desconto do INSS é 7.5%.")
    print(f"O salário líquido do funcionário é {sl}")
elif sb > 1320.01 and sb <= 2571.29:
  sl=sb-(sb*0.09)
  print(f"Funcionário: {nome}")
  print(f"Salário bruto: {sb}")
  print(f"O valor de desconto do INSS é 9%.")
  print(f"O salário líquido do funcionário é {sl}")
elif sb > 2571.30 and sb <= 3856.94:
  sl=sb-(sb*0.12)
  print(f"Funcionário: {nome}")
  print(f"Salário bruto: {sb}")
  print(f"O valor de desconto do INSS é 12%.")
  print(f"O salário líquido do funcionário é {sl}")
else:
  sl=sb-(sb*0.14)
  print(f"Funcionário: {nome}")
  print(f"Salário bruto: {sb}")
  print(f"O valor de desconto do INSS é 14%.")
  print(f"O salário líquido do funcionário é {sl}")
