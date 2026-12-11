# ATIVIDADE 1 - INTEIROS SEM SINAL (Unsigned)
# Sem sinal = só números positivos, de 0 até 2^n - 1
# Exemplo com 8 bits: intervalo de 0 a 255


def decimal_para_binario(decimal, n_bits):
    # Calcula o maior número que cabe em n_bits
    # Ex.: 8 bits -> 2^8 - 1 = 255
    max_val = (2 ** n_bits) - 1

    # Verifica se o número ultrapassa o limite (overflow)
    overflow = decimal > max_val

    if overflow:
        # Quando ocorre overflow, os bits que "sobraram" são descartados
        # O % (módulo) tem o mesmo efeito de manter só os n bits mais baixos
        decimal = decimal % (2 ** n_bits)

    # Converte para string binária com zeros à esquerda até completar n_bits
    # Ex.: format(42, '08b') -> '00101010'
    binario = format(decimal, f'0{n_bits}b')
    return binario, overflow


def binario_para_decimal(binario):
    # int(string, base) converte a string para inteiro na base informada
    # base 2 = binário
    return int(binario, 2)


def teste(decimal, n_bits):
    max_val = (2 ** n_bits) - 1
    print(f"\nTeste: {decimal} em {n_bits} bits  (max representavel: {max_val})")

    binario, overflow = decimal_para_binario(decimal, n_bits)

    if overflow:
        print(f"  OVERFLOW! {decimal} excede o maximo {max_val}")
        print(f"  Bits truncados : {binario}")
        print(f"  Valor resultante: {binario_para_decimal(binario)}")
    else:
        print(f"  Decimal -> Binario : {decimal} -> {binario}")
        print(f"  Binario -> Decimal : {binario} -> {binario_para_decimal(binario)}")
        print("  Sem overflow.")


print("=== ATIVIDADE 1 — INTEIROS SEM SINAL ===")

# Caso 1: valor normal em 8 bits (sem overflow)
teste(42, 8)

# Caso 2: valor máximo exato em 8 bits (sem overflow)
teste(255, 8)

# Caso 3: overflow em 8 bits  (300 > 255)
teste(300, 8)

# Caso 4: overflow em 4 bits  (20 > 15)
teste(20, 4)
