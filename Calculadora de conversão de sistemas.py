# Calculadora de conversão de sistemas numéricos
# Nome do aluno: MANOEL DA SILVA PINTO

# Entrada do número decimal
decimal = int(input("Digite um número decimal: "))

# Conversões
binario = bin(decimal)        # Converte para binário
octal = oct(decimal)          # Converte para octal
hexadecimal = hex(decimal)    # Converte para hexadecimal

# Exibição dos resultados
print("Número decimal:", decimal)
print("Binário:", binario)
print("Octal:", octal)
print("Hexadecimal:", hexadecimal)
