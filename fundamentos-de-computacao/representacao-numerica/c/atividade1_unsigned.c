/*
 * ATIVIDADE 1 - INTEIROS SEM SINAL (Unsigned Integers)
 * =====================================================
 * - Conversão Decimal <-> Binário usando palavras de n bits
 * - Detecção de Overflow (apenas positivo, pois sem sinal)
 * - 4 casos de teste
 *
 * Compilar: gcc atividade1_unsigned.c -o atividade1
 * Executar: ./atividade1
 */

#include <stdio.h>
#include <string.h>

#define MAX_BITS 64

/* -------------------------------------------------------
 * Decimal (unsigned) --> Binário com n bits
 * Retorna: 0 = OK | 1 = OVERFLOW
 * ------------------------------------------------------- */
int decimal_para_binario(unsigned long long decimal, int n_bits, char *resultado) {
    unsigned long long max_val =
        (n_bits == 64) ? 0xFFFFFFFFFFFFFFFFULL : ((1ULL << n_bits) - 1);

    int overflow = 0;
    if (decimal > max_val) {
        overflow = 1;
        decimal = decimal & max_val;   /* trunca para n bits */
    }

    for (int i = n_bits - 1; i >= 0; i--)
        resultado[n_bits - 1 - i] = ((decimal >> i) & 1) ? '1' : '0';
    resultado[n_bits] = '\0';

    return overflow;
}

/* -------------------------------------------------------
 * Binário --> Decimal (unsigned)
 * ------------------------------------------------------- */
unsigned long long binario_para_decimal(const char *binario) {
    unsigned long long resultado = 0;
    int len = strlen(binario);
    for (int i = 0; i < len; i++)
        resultado = resultado * 2 + (binario[i] - '0');
    return resultado;
}

/* -------------------------------------------------------
 * Executa e imprime um caso de teste
 * ------------------------------------------------------- */
void teste(unsigned long long decimal, int n_bits) {
    char binario[MAX_BITS + 1];
    unsigned long long max_val =
        (n_bits == 64) ? 0xFFFFFFFFFFFFFFFFULL : ((1ULL << n_bits) - 1);

    printf("┌─────────────────────────────────────────────┐\n");
    printf("│ Teste: %llu  |  %d bits\n", decimal, n_bits);
    printf("│ Máximo representável: %llu\n", max_val);

    int overflow = decimal_para_binario(decimal, n_bits, binario);

    if (overflow) {
        printf("│ *** OVERFLOW POSITIVO detectado! ***\n");
        printf("│ Valor original   : %llu  (excede o máximo)\n", decimal);
        printf("│ Bits truncados   : %s\n", binario);
        printf("│ Valor resultante : %llu\n", binario_para_decimal(binario));
    } else {
        printf("│ Decimal -> Binário : %llu  ->  %s\n", decimal, binario);
        printf("│ Binário -> Decimal : %s  ->  %llu\n", binario, binario_para_decimal(binario));
        printf("│ Sem overflow.\n");
    }
    printf("└─────────────────────────────────────────────┘\n\n");
}

/* -------------------------------------------------------
 * Main – 4 casos de teste
 * ------------------------------------------------------- */
int main(void) {
    printf("\n╔══════════════════════════════════════════════╗\n");
    printf("║    ATIVIDADE 1 — INTEIROS SEM SINAL          ║\n");
    printf("║    Decimal <-> Binário  |  n bits            ║\n");
    printf("╚══════════════════════════════════════════════╝\n\n");

    /* Caso 1: valor normal em 8 bits (sem overflow) */
    teste(42, 8);

    /* Caso 2: valor máximo exato em 8 bits (sem overflow) */
    teste(255, 8);

    /* Caso 3: overflow em 8 bits (300 > 255) */
    teste(300, 8);

    /* Caso 4: overflow em 4 bits (20 > 15) */
    teste(20, 4);

    return 0;
}
