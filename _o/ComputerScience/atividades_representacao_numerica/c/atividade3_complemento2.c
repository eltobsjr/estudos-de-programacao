/*
 * ATIVIDADE 3 - COMPLEMENTO DE 2 (Two's Complement)
 * ===================================================
 * - Conversão Decimal <-> Binário usando palavras de n bits
 * - Negativo = inverte todos os bits e soma 1
 * - Detecção de Overflow positivo E negativo
 * - 4 casos de teste
 *
 * Compilar: gcc atividade3_complemento2.c -o atividade3
 * Executar: ./atividade3
 */

#include <stdio.h>
#include <string.h>

#define MAX_BITS 64

/* -------------------------------------------------------
 * Decimal (com sinal) --> Complemento de 2 com n bits
 *
 * Para negativos: C2(x) = ~|x| + 1  (sobre n bits)
 *
 * Retorna:  0  = OK
 *           1  = overflow positivo
 *          -1  = overflow negativo
 * ------------------------------------------------------- */
int decimal_para_c2(long long decimal, int n_bits, char *resultado) {
    long long max_val =  (1LL << (n_bits - 1)) - 1;
    long long min_val = -(1LL << (n_bits - 1));

    int overflow = 0;
    if      (decimal > max_val) overflow =  1;
    else if (decimal < min_val) overflow = -1;

    /* Representa em n bits usando máscara (trunca automaticamente) */
    unsigned long long mask = (n_bits == 64)
        ? 0xFFFFFFFFFFFFFFFFULL
        : ((1ULL << n_bits) - 1);
    unsigned long long val = (unsigned long long)decimal & mask;

    for (int i = n_bits - 1; i >= 0; i--)
        resultado[n_bits - 1 - i] = ((val >> i) & 1) ? '1' : '0';
    resultado[n_bits] = '\0';

    return overflow;
}

/* -------------------------------------------------------
 * Complemento de 2 --> Decimal
 * ------------------------------------------------------- */
long long c2_para_decimal(const char *binario) {
    int n_bits = strlen(binario);

    unsigned long long val = 0;
    for (int i = 0; i < n_bits; i++)
        val = val * 2 + (binario[i] - '0');

    /* Extensão de sinal: se o MSB = 1, número é negativo */
    if (binario[0] == '1' && n_bits < 64) {
        unsigned long long mask = (1ULL << n_bits) - 1;
        val |= ~mask;   /* preenche bits superiores com 1 */
    }
    return (long long)val;
}

/* -------------------------------------------------------
 * Mostra passo a passo do complemento de 2 para negativo
 * ------------------------------------------------------- */
void mostrar_passos_negativo(long long decimal, int n_bits) {
    if (decimal >= 0) return;

    long long magnitude = -decimal;
    char mag_bin[MAX_BITS + 1];
    char inv_bin[MAX_BITS + 1];

    /* Passo 1: magnitude em binário */
    unsigned long long mask = (n_bits == 64)
        ? 0xFFFFFFFFFFFFFFFFULL
        : ((1ULL << n_bits) - 1);
    unsigned long long val = (unsigned long long)magnitude & mask;

    for (int i = n_bits - 1; i >= 0; i--)
        mag_bin[n_bits - 1 - i] = ((val >> i) & 1) ? '1' : '0';
    mag_bin[n_bits] = '\0';

    /* Passo 2: inverte todos os bits */
    for (int i = 0; i < n_bits; i++)
        inv_bin[i] = (mag_bin[i] == '0') ? '1' : '0';
    inv_bin[n_bits] = '\0';

    /* Passo 3: soma 1 (resultado é o C2) */
    char c2[MAX_BITS + 1];
    decimal_para_c2(decimal, n_bits, c2);

    printf("│  [Passo 1] |%lld| em binário : %s\n", magnitude, mag_bin);
    printf("│  [Passo 2] Inverte bits    : %s\n", inv_bin);
    printf("│  [Passo 3] Soma 1 (C2)     : %s\n", c2);
}

/* -------------------------------------------------------
 * Executa e imprime um caso de teste
 * ------------------------------------------------------- */
void teste(long long decimal, int n_bits) {
    char binario[MAX_BITS + 1];
    long long max_val =  (1LL << (n_bits - 1)) - 1;
    long long min_val = -(1LL << (n_bits - 1));

    printf("┌─────────────────────────────────────────────┐\n");
    printf("│ Teste: %lld  |  %d bits  (Complemento de 2)\n", decimal, n_bits);
    printf("│ Intervalo: [%lld, %lld]\n", min_val, max_val);

    int overflow = decimal_para_c2(decimal, n_bits, binario);

    if (overflow > 0) {
        printf("│ *** OVERFLOW POSITIVO detectado! ***\n");
        printf("│ Valor original   : %lld  (excede +%lld)\n", decimal, max_val);
        printf("│ Bits em C2       : %s\n", binario);
        printf("│ Interpretação C2 : %lld  (wrapping)\n", c2_para_decimal(binario));
    } else if (overflow < 0) {
        printf("│ *** OVERFLOW NEGATIVO detectado! ***\n");
        printf("│ Valor original   : %lld  (excede %lld)\n", decimal, min_val);
        printf("│ Bits em C2       : %s\n", binario);
        printf("│ Interpretação C2 : %lld  (wrapping)\n", c2_para_decimal(binario));
    } else {
        printf("│ Decimal -> C2 : %lld  ->  %s\n", decimal, binario);
        if (decimal < 0) mostrar_passos_negativo(decimal, n_bits);
        printf("│ C2 -> Decimal : %s  ->  %lld\n", binario, c2_para_decimal(binario));
        printf("│ Sem overflow.\n");
    }
    printf("└─────────────────────────────────────────────┘\n\n");
}

/* -------------------------------------------------------
 * Main – 4 casos de teste
 * ------------------------------------------------------- */
int main(void) {
    printf("\n╔══════════════════════════════════════════════╗\n");
    printf("║    ATIVIDADE 3 — COMPLEMENTO DE 2            ║\n");
    printf("║    Decimal <-> Binário  |  n bits            ║\n");
    printf("╚══════════════════════════════════════════════╝\n\n");

    /* Caso 1: positivo sem overflow — 8 bits */
    teste(42, 8);

    /* Caso 2: negativo sem overflow — mostra os 3 passos do C2 */
    teste(-42, 8);

    /* Caso 3: overflow positivo — 200 > 127 em 8 bits */
    teste(200, 8);

    /* Caso 4: overflow negativo — -200 < -128 em 8 bits */
    teste(-200, 8);

    return 0;
}
