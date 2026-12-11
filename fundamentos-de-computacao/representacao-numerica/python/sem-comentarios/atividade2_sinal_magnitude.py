def decimal_para_sm(decimal, n_bits):
    sinal = 1 if decimal < 0 else 0
    magnitude = abs(decimal)
    max_magnitude = (2 ** (n_bits - 1)) - 1

    overflow = 0
    if magnitude > max_magnitude:
        overflow = -1 if sinal else 1
        magnitude = magnitude % (2 ** (n_bits - 1))

    bits_magnitude = format(magnitude, f'0{n_bits - 1}b')
    return str(sinal) + bits_magnitude, overflow


def sm_para_decimal(binario):
    sinal = int(binario[0])
    magnitude = int(binario[1:], 2)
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
teste(25, 8)
teste(-25, 8)
teste(200, 8)
teste(-200, 8)
