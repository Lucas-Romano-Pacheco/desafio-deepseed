# Resposta do desafio

Esta pasta contém os **três arquivos pedidos no desafio**, idênticos aos enviados no `Lucas_Pacheco.zip`. Para avaliar a entrega, basta o que está aqui.

| Arquivo | Conteúdo |
| --- | --- |
| [`propostas.json`](propostas.json) | Os 7 registros (A a G) conferidos no texto original, com o trecho de origem de cada valor em `fontes` |
| [`classificar.py`](classificar.py) | Programa em Python 3, sem IA e sem dependências, que aplica as regras e explica cada reprovação |
| [`registro.txt`](registro.txt) | IA usada, primeiro pedido, primeira resposta sem alterações, testes e explicação |

## Resultado

| Posição | Proposta | Custo | Prazo | Pessoas |
| --- | --- | --- | --- | --- |
| 1 | A | R$ 2.400 | 4 dias úteis | 60 |
| 2 | B | R$ 2.500 | 3 dias úteis | 60 |
| 3 | F | R$ 3.000 | 5 dias úteis | 50 |
| 4 | G | R$ 0 | 5 dias úteis | 20 |

| Fora | Motivo |
| --- | --- |
| C | Custo de R$ 3.100, acima do limite de R$ 3.000 |
| D | Prazo de entrega não informado (o trecho 06 trata da nota fiscal, não da entrega) |
| E | Prazo de 6 dias úteis, acima do limite de 5 |

A fica à frente de B porque as duas atendem 60 pessoas e A custa menos.

## Como executar

```bash
cd resposta
python classificar.py           # classifica as propostas
python classificar.py --testar  # roda os 8 testes embutidos (8 de 8 passam)
```

## Decisões principais

- **B:** o trecho 02 é versão preliminar; só o trecho 03 (versão final) foi usado.
- **D:** os "2 dias úteis" do trecho 06 são o prazo da nota fiscal. O prazo de entrega fica `null` e a proposta sai por falta de dado.
- **G:** o custo R$ 0 está escrito no texto, então é valor (0), não dado faltante (`null`).
- **F:** R$ 3.000 e 5 dias estão exatamente no limite, que vale; por isso é aprovada.

O detalhamento completo de cada etapa está no [RELATORIO.md](../RELATORIO.md).
