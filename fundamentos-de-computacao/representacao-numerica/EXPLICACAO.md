# Atividades — Representação Numérica em Binário

> Disciplina: Organização e Arquitetura de Computadores  
> Linguagem usada: Python 3

---

## Conceitos gerais

Computadores armazenam números em binário usando uma quantidade fixa de bits (ex.: 8 bits).  
O problema central é: **como representar números inteiros (positivos e negativos) com n bits?**  
Cada atividade aborda uma estratégia diferente para isso.

---

## Atividade 1 — Inteiros sem sinal (Unsigned)

**Arquivo:** `python/atividade1_unsigned.py`

### Conceito

Só representa números **positivos** (0 até 2ⁿ − 1).  
Com 8 bits, o intervalo é de 0 a 255.  
Não existe bit de sinal — todos os bits representam a magnitude.

| Bits | Mínimo | Máximo |
|------|--------|--------|
| 4    | 0      | 15     |
| 8    | 0      | 255    |
| 16   | 0      | 65535  |

### Como o código funciona

```
decimal_para_binario(decimal, n_bits)
```
- Calcula o máximo representável: `2ⁿ - 1`
- Se o número for maior que o máximo → **overflow**
- Em caso de overflow, trunca o número com `decimal % 2ⁿ`
- Converte para binário com `format(valor, '0nb')`

```
binario_para_decimal(binario)
```
- Usa `int(binario, 2)` para converter binário → decimal

### Casos de teste e o que mostram

| Teste       | O que demonstra                              |
|-------------|----------------------------------------------|
| `42` em 8 bits  | Conversão normal, sem overflow           |
| `255` em 8 bits | Valor máximo exato, sem overflow         |
| `300` em 8 bits | 300 > 255 → **overflow**, trunca para 44 |
| `20` em 4 bits  | 20 > 15 → **overflow**, trunca para 4   |

### Overflow aqui

Com sem sinal, só existe overflow positivo. O número simplesmente "estoura" o limite superior.

---

## Atividade 2 — Sinal e Magnitude

**Arquivo:** `python/atividade2_sinal_magnitude.py`

### Conceito

Representa números **positivos e negativos**.  
O **bit mais significativo (MSB)** indica o sinal:
- `0` → positivo
- `1` → negativo

Os **n−1 bits restantes** guardam o valor absoluto (magnitude).

Com 8 bits: intervalo de −127 a +127.  
_(Note: existem duas representações do zero: `00000000` e `10000000`)_

| Bits | Mínimo | Máximo |
|------|--------|--------|
| 4    | −7     | +7     |
| 8    | −127   | +127   |

### Como o código funciona

```
decimal_para_sm(decimal, n_bits)
```
- Separa o sinal (`0` ou `1`) e calcula `abs(decimal)`
- Máximo da magnitude: `2^(n-1) - 1`
- Se a magnitude ultrapassar o máximo → overflow (positivo ou negativo)
- Concatena o bit de sinal com os bits da magnitude

```
sm_para_decimal(binario)
```
- Lê o primeiro bit como sinal
- Interpreta os bits restantes como magnitude
- Retorna `magnitude` positivo ou negativo conforme o sinal

### Casos de teste e o que mostram

| Teste        | O que demonstra                                 |
|--------------|-------------------------------------------------|
| `25` em 8 bits   | Positivo normal → `0_0011001`               |
| `−25` em 8 bits  | Negativo normal → `1_0011001`               |
| `200` em 8 bits  | 200 > 127 → **overflow positivo**, trunca   |
| `−200` em 8 bits | −200 < −127 → **overflow negativo**, trunca |

### Problema dessa representação

- Dois zeros: `+0 = 00000000` e `−0 = 10000000`
- Aritmética é mais complicada (hardware precisa tratar o sinal separadamente)

---

## Atividade 3 — Complemento de 2

**Arquivo:** `python/atividade3_complemento2.py`

### Conceito

É a representação usada por **todos os computadores modernos** para inteiros com sinal.  
Com n bits: intervalo de −2^(n−1) até 2^(n−1) − 1.

Com 8 bits: −128 a +127.

| Bits | Mínimo | Máximo |
|------|--------|--------|
| 4    | −8     | +7     |
| 8    | −128   | +127   |

**Para obter o complemento de 2 de um número negativo:**
1. Escreve o valor absoluto em binário
2. Inverte todos os bits (complemento de 1)
3. Soma 1

**Exemplo: −42 em 8 bits**
```
Passo 1: 42 em binário   → 00101010
Passo 2: Inverte bits    → 11010101
Passo 3: Soma 1          → 11010110
```

### Como o código funciona

```
decimal_para_c2(decimal, n_bits)
```
- Detecta overflow comparando com o intervalo [min_val, max_val]
- Usa máscara de bits: `decimal & (2ⁿ - 1)` — isso aplica o complemento de 2 automaticamente em Python

```
c2_para_decimal(binario)
```
- Se o MSB for `1` (número negativo) → subtrai `2ⁿ` do valor inteiro lido
- Isso é chamado de **extensão de sinal**

```
mostrar_passos(decimal, n_bits)
```
- Exibe os 3 passos do algoritmo de complemento de 2 para fins didáticos

### Casos de teste e o que mostram

| Teste         | O que demonstra                                     |
|---------------|-----------------------------------------------------|
| `42` em 8 bits    | Positivo → `00101010`, sem passos extras        |
| `−42` em 8 bits   | Negativo → exibe os 3 passos do C2              |
| `200` em 8 bits   | 200 > 127 → **overflow positivo**, wrapping     |
| `−200` em 8 bits  | −200 < −128 → **overflow negativo**, wrapping   |

### Vantagens do Complemento de 2

- **Um único zero:** `00000000`
- **Subtração vira adição:** `A − B = A + (−B)` → hardware mais simples
- É o padrão usado em todos os processadores modernos

### Overflow em C2

Quando ocorre overflow, os bits sofrem **wrapping**: o valor "volta" pelo outro extremo do intervalo.  
Exemplo: 200 em 8 bits C2 tem bits `11001000`, que interpretado em C2 é −56.

---

## Resumo comparativo

| Representação     | Sinal? | Zeros | Intervalo (8 bits) | Usado hoje? |
|-------------------|--------|-------|--------------------|-------------|
| Sem sinal         | Não    | 1     | 0 a 255            | Sim (endereços, índices) |
| Sinal e Magnitude | Sim    | 2     | −127 a +127        | Não (hardware complexo)  |
| Complemento de 2  | Sim    | 1     | −128 a +127        | **Sim — padrão atual**   |

---

## Como executar

```bash
python3 atividade1_unsigned.py
python3 atividade2_sinal_magnitude.py
python3 atividade3_complemento2.py
```
