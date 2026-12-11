/*
 * ATIVIDADE 2 - REPRESENTAÇÃO DE SINAL E MAGNITUDE
 * ==================================================
 * - Conversão Decimal <-> Binário usando palavras de n bits
 * - Bit mais significativo = sinal  (0 = positivo, 1 = negativo)
 * - Demais bits = magnitude do valor absoluto
 * - Detecção de Overflow positivo E negativo
 * - 4 casos de teste
 *
 * Compilar: gcc atividade2_sinal_magnitude.c -o atividade2
 * Executar: ./atividade2
 */

#include <stdio.h>
#include <string.h>
#include <stdlib.h>   /* abs() */

#define MAX_BITS 64

/* -------------------------------------------------------
 * Decimal (com sinal) --> Sinal e Magnitude com n bits
 *
 * Layout:  [sinal (1 bit)] [magnitude (n-1 bits)]
 *
 * Retorna:  0  = OK
 *           1  = overflow positivo
 *          -1  = overflow negativo
 * ------------------------------------------------------- */
int decimal_para_sm(long long decimal, int n_bits, char *resultado) {
    int sinal       = (decimal < 0) ? 1 : 0;
    long long magn  = (decimal < 0) ? -decimal : decimal;
    long long max_m = (1LL << (n_bits - 1)) - 1;   /* máximo da magnitude */

    int overflow = 0;
    if (magn > max_m) {
        overflow = sinal ? -1 : 1;
        magn     = magn & max_m;   /* trunca magnitude */
    }

    /* Bit de sinal */
    resultado[0] = sinal ? '1' : '0';

    /* Magnitude nos (n-1) bits restantes */
    for (int i = n_bits - 2; i >= 0; i--)
        resultado[n_bits - 1 - i] = ((magn >> i) & 1) ? '1' : '0';
    resultado[n_bits] = '\0';

    return overflow;
}

/* -------------------------------------------------------
 * Sinal e Magnitude --> Decimal
 * ------------------------------------------------------- */
long long sm_para_decimal(const char *binario) {
    int n_bits = strlen(binario);
    int sinal  = binario[0] - '0';
    long long magn = 0;

    for (int i = 1; i < n_bits; i++)
        magn = magn * 2 + (binario[i] - '0');

    return sinal ? -magn : magn;
}

/* -------------------------------------------------------
 * Executa e imprime um caso de teste
 * ------------------------------------------------------- */
void teste(long long decimal, int n_bits) {
    char binario[MAX_BITS + 1];
    long long max_val =  (1LL << (n_bits - 1)) - 1;
    long long min_val = -(1LL << (n_bits - 1)) + 1;   /* S+M: -max_val */

    printf("┌─────────────────────────────────────────────┐\n");
    printf("│ Teste: %lld  |  %d bits  (Sinal e Magnitude)\n", decimal, n_bits);
    printf("│ Intervalo: [%lld, %lld]\n", min_val, max_val);

    int overflow = decimal_para_sm(decimal, n_bits, binario);

    if (overflow > 0) {
        printf("│ *** OVERFLOW POSITIVO detectado! ***\n");
        printf("│ Valor original   : %lld  (excede +%lld)\n", decimal, max_val);
        printf("│ Bits truncados   : %s\n", binario);
        printf("│ Valor resultante : %lld\n", sm_para_decimal(binario));
    } else if (overflow < 0) {
        printf("│ *** OVERFLOW NEGATIVO detectado! ***\n");
        printf("│ Valor original   : %lld  (excede %lld)\n", decimal, min_val);
        printf("│ Bits truncados   : %s\n", binario);
        printf("│ Valor resultante : %lld\n", sm_para_decimal(binario));
    } else {
        printf("│ Decimal -> S+M : %lld  ->  %s\n", decimal, binario);
        printf("│ S+M -> Decimal : %s  ->  %lld\n", binario, sm_para_decimal(binario));
        printf("│ Sem overflow.\n");
    }
    printf("└─────────────────────────────────────────────┘\n\n");
}

/* -------------------------------------------------------
 * Main – 4 casos de teste
 * ------------------------------------------------------- */
int main(void) {
    printf("\n╔══════════════════════════════════════════════╗\n");
    printf("║    ATIVIDADE 2 — SINAL E MAGNITUDE           ║\n");
    printf("║    Decimal <-> Binário  |  n bits            ║\n");
    printf("╚══════════════════════════════════════════════╝\n\n");

    /* Caso 1: positivo sem overflow — 8 bits, max=127 */
    teste(25, 8);

    /* Caso 2: negativo sem overflow — 8 bits, min=-127 */
    teste(-25, 8);

    /* Caso 3: overflow positivo — 200 > 127 em 8 bits */
    teste(200, 8);

    /* Caso 4: overflow negativo — -200 < -127 em 8 bits */
    teste(-200, 8);

    return 0;
}
