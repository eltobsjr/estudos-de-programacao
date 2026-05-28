# ATIVIDADE 3 - COMPLEMENTO DE 2
# Padrão usado por todos os processadores modernos para representar inteiros com sinal
# Regra para negativos: escreve o valor absoluto em binário, inverte todos os bits, soma 1
# Exemplo com 8 bits: intervalo de -128 a +127


def decimal_para_c2(decimal, n_bits):
    # Limites do intervalo para n bits em complemento de 2
    # Máximo: 2^(n-1) - 1  ->  com 8 bits: +127
    # Mínimo: -2^(n-1)     ->  com 8 bits: -128
    max_val =  (2 ** (n_bits - 1)) - 1
    min_val = -(2 ** (n_bits - 1))

    # Verifica se o número está fora do intervalo representável
    overflow = 0
    if   decimal > max_val: overflow =  1   # estourou pelo lado positivo
    elif decimal < min_val: overflow = -1   # estourou pelo lado negativo

    # O operador & com a máscara (2^n - 1) mantém apenas os n bits menos significativos
    # Em Python, números negativos já são armazenados internamente em complemento de 2,
    # então isso funciona automaticamente para positivos e negativos
    # Ex.: -42 & 0xFF (255) -> 11010110 (que é -42 em C2 de 8 bits)
    valor = decimal & ((2 ** n_bits) - 1)
    return format(valor, f'0{n_bits}b'), overflow


def c2_para_decimal(binario):
    n_bits = len(binario)
    # Lê os bits como número inteiro sem sinal primeiro
    valor = int(binario, 2)

    # Se o MSB (bit mais à esquerda) for 1, o número é negativo em C2
    # Para converter: subtrai 2^n do valor lido
    # Ex.: 11010110 -> 214 - 256 = -42
    if binario[0] == '1':
        valor -= 2 ** n_bits
    return valor


def mostrar_passos(decimal, n_bits):
    # Exibe os 3 passos do algoritmo de complemento de 2 para números negativos
    magnitude = abs(decimal)

    # Passo 1: escreve o valor absoluto em binário
    passo1 = format(magnitude, f'0{n_bits}b')

    # Passo 2: inverte cada bit (0 vira 1, 1 vira 0) — chamado de complemento de 1
    passo2 = ''.join('1' if b == '0' else '0' for b in passo1)

    # Passo 3: soma 1 ao resultado — isso é o complemento de 2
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

# Caso 1: positivo sem overflow — 8 bits
teste(42, 8)

# Caso 2: negativo sem overflow — mostra os 3 passos do C2
teste(-42, 8)

# Caso 3: overflow positivo — 200 > 127 em 8 bits
teste(200, 8)

# Caso 4: overflow negativo — -200 < -128 em 8 bits
teste(-200, 8)
