def decimal_para_c2(decimal, n_bits):
    max_val =  (2 ** (n_bits - 1)) - 1
    min_val = -(2 ** (n_bits - 1))

    overflow = 0
    if   decimal > max_val: overflow =  1
    elif decimal < min_val: overflow = -1

    valor = decimal & ((2 ** n_bits) - 1)
    return format(valor, f'0{n_bits}b'), overflow


def c2_para_decimal(binario):
    n_bits = len(binario)
    valor = int(binario, 2)
    if binario[0] == '1':
        valor -= 2 ** n_bits
    return valor


def mostrar_passos(decimal, n_bits):
    magnitude = abs(decimal)
    passo1 = format(magnitude, f'0{n_bits}b')
    passo2 = ''.join('1' if b == '0' else '0' for b in passo1)
    passo3, _ = decimal_para_c2(decimal, n_bits)
    print(f"  Passo 1 - magnitude em binario : {passo1}")
    print(f"  Passo 2 - inverte os bits      : {passo2}")
    print(f"  Passo 3 - soma 1 (resultado C2): {passo3}")


def teste(decimal, n_bits):
    max_val =  (2 ** (n_bits - 1)) - 1
    min_val = -(2 ** (n_bits - 1))
    print(f"\nTeste: {decimal} em {n_bits} bits  (intervalo: [{min_val}, {max_val}])")

    binario, overflow = decimal_para_c2(decimal, n_bits)

    if overflow > 0:
        print(f"  OVERFLOW POSITIVO! {decimal} excede +{max_val}")
        print(f"  Bits em C2      : {binario}")
        print(f"  Interpretacao C2: {c2_para_decimal(binario)}  (wrapping)")
    elif overflow < 0:
        print(f"  OVERFLOW NEGATIVO! {decimal} excede {min_val}")
        print(f"  Bits em C2      : {binario}")
        print(f"  Interpretacao C2: {c2_para_decimal(binario)}  (wrapping)")
    else:
        print(f"  Decimal -> C2 : {decimal} -> {binario}")
        if decimal < 0:
            mostrar_passos(decimal, n_bits)
        print(f"  C2 -> Decimal : {binario} -> {c2_para_decimal(binario)}")
        print("  Sem overflow.")


print("=== ATIVIDADE 3 — COMPLEMENTO DE 2 ===")
teste(42, 8)
teste(-42, 8)
teste(200, 8)
teste(-200, 8)
