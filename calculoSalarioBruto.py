# UMC
# Engenharia de Software
# Linguagem Python
# CÁLCULO DO SALÁRIO BRUTO 

import os

cor = '\033[1;32;40m' # FONTE VERDE
cor1 = '\033[1;35;40m' # FONTE MAGENTA
fim = '\033[0m' # FONTE PADRÃO

# CABEÇALHO
linhas = "=" * 70
tit1 = "RELATÓRIO REFERENTE AO SALÁRIO FINAL"
tit2 = "RECIBO REFERENTE AO SALÁRIO FINAL DO TRABALHADOR"

print (f'{cor1}{linhas}')
print (f"={tit1:^68}=")
print (f'{linhas}')

# ENTRADA DE DADOS
valorHora = float(input("Insira o valor referente a cada hora trabalhada, em R$: "))
horasNormais = float(input("Insira a quantidade de horas trabalhadas: "))
horasExtras = float(input("Insira a quantidade de horas extras trabalhadas: "))
percentualHorasEx = float(input("Insira o percentual adicional perante cada hora extra, ex 4.5% : "))
descontoINSS = float(input("Insira a porcentagem referente a taxa de desconto aplicada pelo INSS: "))

# PROCESSAMENTO DE DADOS
horasTotais = (horasNormais + horasExtras) # Horas totais
salarioHN = (valorHora * horasNormais)
salarioHEX = (valorHora * horasExtras)
salFinalHEX = salarioHEX + (salarioHEX * percentualHorasEx / 100)
somaSalario = (salarioHN + salarioHEX)
taxaINSS = (somaSalario * descontoINSS / 100) # Valor da taxa descontada pelo INSS
salarioBruto = (somaSalario - taxaINSS)

# SAÍDA DE DADOS
os.system("cls") # Limpeza do terminal

relatorio = f'''
    {linhas}
    {tit2:^68}
    {linhas}
    Horas Totais = {horasTotais} h
    Horas Extras = {horasExtras} h
    Percentual por Hora Extra = {percentualHorasEx:.2f} %
    Taxa de Desconto do INSS = {descontoINSS:.2f} %
    Salário Bruto Total = R$ {salarioBruto:.2f}
    {linhas}
    '''

print (f'{cor}{relatorio}') # Saída final do salário