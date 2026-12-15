# Classificação de propostas: Desafio técnico DeepSeed

[![Testes](https://github.com/Lucas-Romano-Pacheco/desafio-deepseed/actions/workflows/testes.yml/badge.svg)](https://github.com/Lucas-Romano-Pacheco/desafio-deepseed/actions/workflows/testes.yml)
![Python 3](https://img.shields.io/badge/python-3.10%20%7C%203.12%20%7C%203.13-blue)
![Sem dependências](https://img.shields.io/badge/depend%C3%AAncias-nenhuma-brightgreen)

Solução do desafio técnico da DeepSeed para a vaga de **Estágio em Inteligência Artificial**, por **Lucas Romano Pacheco**.

O desafio pede três coisas: usar uma IA para extrair dados de sete propostas escritas em texto livre, conferir cada valor contra o texto original e escrever um programa em Python, **sem IA**, que aplica as regras de aprovação e ordenação.

> ✅ **Avaliador:** os três arquivos da entrega (`propostas.json`, `classificar.py` e `registro.txt`) estão na pasta **[resposta/](resposta/)**, com um resumo do resultado.
>
> 📄 O passo a passo completo, com o motivo de cada decisão, está no **[RELATORIO.md](RELATORIO.md)**.

## Resultado

Quatro das sete propostas são aprovadas, nesta ordem: **A, B, F e G**.

```text
Propostas aprovadas (em ordem):
  1. A | custo R$ 2.400,00 | prazo 4 dias úteis | 60 pessoas
  2. B | custo R$ 2.500,00 | prazo 3 dias úteis | 60 pessoas
  3. F | custo R$ 3.000,00 | prazo 5 dias úteis | 50 pessoas
  4. G | custo R$ 0,00 | prazo 5 dias úteis | 20 pessoas

Propostas fora da classificação:
  C: custo de R$ 3.100,00 acima do limite de R$ 3.000,00
  D: falta dado: prazo de entrega não informado
  E: prazo de 6 dias úteis acima do limite de 5
```

## Como executar

Requer apenas Python 3, sem dependências externas.

```bash
python resposta/classificar.py                            # classifica o resposta/propostas.json
python resposta/classificar.py --testar                   # roda os 8 testes embutidos
python resposta/classificar.py testes/teste_limites.json  # classifica outro arquivo
```

No Windows, troque `python` por `py` se necessário.

## Como funciona

| Etapa | O que foi feito | Onde está |
| --- | --- | --- |
| 1. Extração com IA | Os trechos 01 a 09 foram enviados ao ChatGPT pedindo custo, prazo de entrega, pessoas, trecho de origem de cada valor e `null` para o que faltasse | [`etapa1/`](etapa1/) |
| 2. Conferência | Os 21 valores foram conferidos um a um no texto original e gravados como números, com a fonte de cada um | [`resposta/propostas.json`](resposta/propostas.json) |
| 3. Classificação | Programa determinístico que valida o JSON, aplica as regras e explica cada reprovação | [`resposta/classificar.py`](resposta/classificar.py) |

Regras aplicadas pelo programa:

- Campo `null` tira a proposta da classificação por falta de dado. **Zero é valor**, não dado faltante.
- Aprovada se **custo ≤ R$ 3.000** e **prazo ≤ 5 dias úteis** (os limites exatos valem).
- Aprovadas ordenadas por **pessoas (desc)**, depois **custo (asc)**, depois **código (asc)**.

Os dois pontos que exigiram mais cuidado na leitura:

- **Proposta B:** o trecho 02 é uma versão preliminar, então só o trecho 03 foi usado.
- **Proposta D:** o trecho 06 fala em 2 dias úteis para a *nota fiscal*, não para a entrega. O prazo de entrega continua sem informação, então fica `null` e a proposta sai da classificação.

## Testes

O programa traz 8 testes embutidos (`python resposta/classificar.py --testar`) que cobrem os dados reais, os limites exatos, valores um acima do limite, zero como valor, `null` em cada campo, os três níveis de desempate e a recusa de JSON inválido (código repetido e número entre aspas).

Os testes também rodam automaticamente no GitHub Actions a cada push, em Python 3.10, 3.12 e 3.13. O esperado e o obtido de cada execução estão em [`testes/`](testes/).

## Estrutura do repositório

```text
.
├── resposta/               # ⭐ os 3 arquivos da entrega, iguais aos do zip
│   ├── README.md           # resumo do resultado e das decisões para o avaliador
│   ├── propostas.json      # os 7 registros conferidos, com a fonte de cada valor
│   ├── classificar.py      # programa de classificação (Python 3, sem IA)
│   └── registro.txt        # IA usada, primeiro pedido, primeira resposta crua e testes
├── RELATORIO.md            # explicação detalhada de cada etapa e decisão
├── etapa1/
│   ├── pedido.txt          # pedido exato enviado à IA
│   ├── resposta_crua.md    # primeira resposta da IA, sem edição
│   └── LEIA.txt            # contexto da chamada (IA, data, formato)
└── testes/
    ├── teste_limites.json  # casos de borda extras
    ├── esperado.txt        # resultado esperado de cada teste
    └── resultados.txt      # saída real das execuções
```

## Uso de IA

A IA foi usada na extração dos dados (Etapa 1) e como apoio na escrita do código, como o desafio permite. Todos os valores foram conferidos manualmente e a lógica do programa foi revisada contra as regras. O `resposta/classificar.py` não faz nenhuma chamada a IA.

## Autor

**Lucas Romano Pacheco** · [GitHub](https://github.com/Lucas-Romano-Pacheco)
