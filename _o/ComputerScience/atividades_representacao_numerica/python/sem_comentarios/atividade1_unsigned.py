def decimal_para_binario(decimal, n_bits):
    max_val = (2 ** n_bits) - 1
    overflow = decimal > max_val
    if overflow:
        decimal = decimal % (2 ** n_bits)
    binario = format(decimal, f'0{n_bits}b')
    return binario, overflow


def binario_para_decimal(binario):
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
teste(42, 8)
teste(255, 8)
teste(300, 8)
teste(20, 4)
