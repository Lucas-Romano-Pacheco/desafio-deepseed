# Desafio técnico DeepSeed: Estágio em Inteligência Artificial

Solução do desafio de classificação das propostas A a G, feita por Lucas Romano Pacheco.

**Para entender cada passo e o motivo de cada decisão, leia o [RELATORIO.md](RELATORIO.md).**

Resumo: usei IA para extrair os dados dos textos, conferi os 21 valores no texto original, salvei o resultado em `propostas.json` e escrevi o `classificar.py`, que aplica as regras sem chamar IA. Aprovadas, em ordem: A, B, F e G.

## Como rodar

```
python classificar.py        # Windows: py classificar.py
```

O programa lê o `propostas.json` da mesma pasta, usa só a biblioteca padrão do Python 3 e não chama IA.
Para rodar os testes embutidos (8 casos, com esperado e obtido): `python classi## Resultado

```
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

zo 5 dias uteis | 20 pessoas

Propostas fora da classificacao:
  C: custo R$ 3.100,00 acima do limite de R$ 3.000,00
  D: falta dado: prazo de entrega nao informado
  E: prazo de 6 dias uteis acima do limite de 5
```

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `propostas.json` | Os sete registros conferidos, com a fonte (trecho) de cada valor |
| `classificar.py` | Programa que aplica as regras e imprime aprovadas e reprovadas com motivo |
| `registro.txt` | IA usada, primeiro pedido, primeira resposta sem alterações, testes e explicação |
| `RELATORIO.md` | Explicação detalhada de cada etapa e do motivo de cada decisão |
| `etapa1/` | Pedido enviado à IA e resposta crua, em arquivos separados |
| `testes/` | Arquivo de casos de borda, esperado e resultados obtidos |
