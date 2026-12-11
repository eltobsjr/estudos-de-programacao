# ATIVIDADE 2 - SINAL E MAGNITUDE
# Ideia: usar 1 bit só para o sinal e os restantes para o valor absoluto
# Bit mais significativo (MSB): 0 = positivo, 1 = negativo
# Exemplo com 8 bits: 1 bit de sinal + 7 bits de magnitude -> intervalo -127 a +127


def decimal_para_sm(decimal, n_bits):
    # Determina o bit de sinal: 1 se negativo, 0 se positivo
    sinal = 1 if decimal < 0 else 0

    # A magnitude é sempre o valor absoluto (sem o sinal)
    magnitude = abs(decimal)

    # Com n bits, o primeiro é o sinal, então sobram n-1 bits para a magnitude
    # Máximo da magnitude: 2^(n-1) - 1  ->  com 8 bits: 2^7 - 1 = 127
    max_magnitude = (2 ** (n_bits - 1)) - 1

    overflow = 0
    if magnitude > max_magnitude:
        # Define se foi overflow positivo (+1) ou negativo (-1)
        overflow = -1 if sinal else 1
        # Descarta os bits que não cabem (mantém só os n-1 bits mais baixos)
        magnitude = magnitude % (2 ** (n_bits - 1))

    # Converte a magnitude para binário com n-1 bits
    bits_magnitude = format(magnitude, f'0{n_bits - 1}b')

    # Concatena o bit de sinal com os bits da magnitude
    # Ex.: sinal=1, magnitude=0011001 -> '10011001'
    return str(sinal) + bits_magnitude, overflow


def sm_para_decimal(binario):
    # Primeiro bit é o sinal
    sinal = int(binario[0])

    # Os bits restantes formam a magnitude (valor absoluto)
    magnitude = int(binario[1:], 2)

    # Aplica o sinal: se sinal=1 o número é negativo
    return -magnitude if sinal else magnitude


def teste(decimal, n_bits):
    max_val = (2 ** (n_bits - 1)) - 1
    min_val = -max_val
    print(f"\nTeste: {decimal} em {n_bits} bits  (intervalo: [{min_val}, {max_val}])")

    binario, overflow = decimal_para_sm(decimal, n_bits)

    if overflow > 0:
        print(f"  OVERFLOW POSITIVO! {decimal} excede +{max_val}")
        print(f"  Bits truncados  : {binario}")
        print(f"  Valor resultante: {sm_para_decimal(binario)}")
    elif overflow < 0:
        print(f"  OVERFLOW NEGATIVO! {decimal} excede {min_val}")
        print(f"  Bits truncados  : {binario}")
        print(f"  Valor resultante: {sm_para_decimal(binario)}")
    else:
        print(f"  Decimal -> S+M : {decimal} -> {binario}")
        print(f"  S+M -> Decimal : {binario} -> {sm_para_decimal(binario)}")
        print("  Sem overflow.")


print("=== ATIVIDADE 2 — SINAL E MAGNITUDE ===")

# Caso 1: positivo sem overflow — 8 bits, max=127
teste(25, 8)

# Caso 2: negativo sem overflow — 8 bits, min=-127
teste(-25, 8)

# Caso 3: overflow positivo — 200 > 127 em 8 bits
teste(200, 8)

# Caso 4: overflow negativo — -200 < -127 em 8 bits
teste(-200, 8)
