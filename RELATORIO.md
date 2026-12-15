# Relatório do desafio técnico DeepSeed

## Resumo

Quatro das sete propostas atendem às regras. A ordem final é **A, B, F e G**. As propostas C, D e E ficam fora: C custa R$ 3.100, D não informa o prazo de entrega e E entrega em 6 dias úteis.

O trabalho seguiu as três etapas do desafio. Primeiro usei uma IA para extrair os dados dos textos. Depois conferi cada valor no texto original e salvei o resultado em `propostas.json`. Por fim, escrevi o `classificar.py`, que aplica as regras sem chamar IA, e testei o programa com dois conjuntos de dados.

| Arquivo | O que contém |
| --- | --- |
| `resposta/propostas.json` | Os sete registros conferidos, com a fonte de cada valor |
| `resposta/classificar.py` | O programa em Python 3 que lê o JSON e classifica as propostas |
| `resposta/registro.txt` | A IA usada, o primeiro pedido, a primeira resposta sem alterações e os testes |

## Etapa 1: extração dos dados com IA

Usei o ChatGPT (chatgpt.com, versão gratuita) em 10/12/2026. A interface não mostrou qual modelo respondeu. A primeira resposta foi guardada exatamente como veio, antes de qualquer conferência.

O pedido partiu da sugestão do próprio desafio, com três ajustes:

- **Pedi o custo total e o prazo de entrega dos materiais.** O trecho 06 fala de prazo da nota fiscal, então deixei claro que o prazo pedido é o da entrega.
- **Pedi o trecho de origem de cada valor.** Isso facilita a conferência da Etapa 2 e já prepara o campo `fontes` do JSON.
- **Pedi null para valores ausentes e só a versão final.** São as regras do desafio. Colocá-las no pedido reduz a chance de a IA preencher um dado que não existe ou usar o orçamento preliminar da proposta B.

Colei apenas os trechos 01 a 09. O exemplo X ficou de fora para que a IA não o tratasse como uma oitava proposta.

A IA devolveu uma tabela com os sete valores, outra com o trecho de cada um e duas observações: ignorou o trecho 02 por ser preliminar e manteve null no prazo da D, porque o trecho 06 trata da nota fiscal.

## Etapa 2: conferência e propostas.json

Conferi os 21 valores um a um no texto original. A resposta da IA estava correta em todos, então nada foi corrigido. A tabela mostra o valor final de cada campo, a fonte e a decisão que exigiu mais cuidado.

| Proposta | Custo (R$) | Prazo (dias úteis) | Pessoas | Fonte | Decisão e motivo |
| --- | --- | --- | --- | --- | --- |
| A | 2400 | 4 | 60 | 01 | "R$ 2,4 mil" foi convertido para 2400, como no exemplo X do desafio |
| B | 2500 | 3 | 60 | 03 | O trecho 02 é preliminar e foi substituído pelo 03, que é a versão final |
| C | 3100 | 2 | 90 | 04 | Valores lidos direto do texto |
| D | 2200 | null | 80 | 05 | O trecho 06 informa 2 dias para a nota fiscal, não para a entrega, e diz que a entrega segue em aberto. Um trecho complementar só vale se informar exatamente o dado procurado, então o prazo fica null e a fonte do prazo também |
| E | 1800 | 6 | 70 | 07 | Valores lidos direto do texto |
| F | 3000 | 5 | 50 | 08 | Valores exatamente no limite, mantidos como estão |
| G | 0 | 5 | 20 | 09 | O texto diz que o custo total é R$ 0. Zero escrito é um valor, não um dado faltante, então fica 0 e não null |

Os valores foram gravados como números inteiros, sem aspas, e cada campo tem sua fonte no objeto `fontes`. Assim o programa compara números diretamente e quem ler o JSON consegue voltar ao trecho de cada dado.

O valor que conferi com mais cuidado foi o prazo da D. Um leitor apressado, humano ou IA, poderia usar os "2 dias úteis" do trecho 06 e aprovar a proposta por engano.

## Etapa 3: programa e testes

O `classificar.py` usa só a biblioteca padrão do Python 3 e não chama IA. Usei IA para ajudar a escrever o código, como o desafio permite, e revisei a lógica contra as regras. Ele roda com `python classificar.py` e lê o `propostas.json` da mesma pasta.

O programa segue estes passos:

1. **Verifica dados faltantes primeiro.** Se custo, prazo ou pessoas for null, a proposta sai por falta de dado e o programa informa qual campo faltou. A checagem usa `is None`, para que um zero nunca seja tratado como ausente.
2. **Aplica os limites com "menor ou igual".** Custo até 3000 e prazo até 5 passam, porque o desafio diz que R$ 3.000 e 5 dias úteis valem. Se os dois limites forem ultrapassados, o programa mostra os dois motivos.
3. **Ordena as aprovadas por uma chave única.** A chave é (pessoas decrescente, custo crescente, código crescente), que reproduz a regra de desempate em uma linha.
4. **Imprime as aprovadas e depois as que ficaram fora.** Cada aprovada mostra código, custo, prazo e pessoas. Cada reprovada mostra o motivo.

Os limites ficam em constantes no início do arquivo, para facilitar uma mudança de regra. Antes de classificar, o programa valida o JSON. Se o arquivo estiver ausente, malformado, com campo faltando, com número entre aspas ou com código repetido, ele mostra uma mensagem de erro em português em vez de um erro do Python.

Os testes ficam dentro do próprio programa e rodam com `python classificar.py --testar`. Assim o avaliador consegue repeti-los só com os três arquivos do zip.

| Teste | Comando | Esperado | Obtido |
| --- | --- | --- | --- |
| 1 | `python classificar.py` | Aprovadas A, B, F, G. Fora: C por custo, D por prazo null, E por prazo | Igual ao esperado |
| 2 | `python classificar.py --testar` | Os 8 casos passam: dados reais, limites exatos, um real ou um dia acima, zero como valor, null em cada campo, os três níveis de desempate, código repetido e número entre aspas | 8 de 8 passaram |

O teste 2 existe porque os dados reais não cobrem todos os casos das regras, como um empate em pessoas e custo ao mesmo tempo.

## Como cada regra foi aplicada

Cada regra da seção 2 do desafio virou uma decisão nos dados ou uma linha do programa.

| Regra do desafio | Como apliquei | Propostas afetadas |
| --- | --- | --- |
| Usar só a versão final. Versão preliminar não é fonte | Descartei o trecho 02, que se declara preliminar e substituído pelo 03 | B usa só o trecho 03 (R$ 2.500, 3 dias, 60 pessoas) |
| Trecho complementar só vale se informar exatamente o dado procurado | O trecho 06 informa o prazo da nota fiscal, não o da entrega dos materiais, e confirma que a entrega segue em aberto. Por isso não serve como fonte do prazo | D fica com prazo null |
| Dado não informado vira null e tira a proposta da classificação | No JSON, o valor e a fonte desse campo ficam null. No programa, a checagem de null vem antes dos limites | D fica fora por falta de prazo |
| Zero escrito no texto é valor, não dado faltante | O custo de G foi gravado como 0. O programa testa `is None`, então 0 não é confundido com ausência | G entra normalmente |
| Custo até R$ 3.000 e prazo até 5 dias úteis. Os limites exatos valem | Comparações com "menor ou igual". Cada reprovação informa qual limite passou | C fora (R$ 3.100), E fora (6 dias). F (R$ 3.000, 5 dias) e G (5 dias) entram |
| Ordenar por mais pessoas, depois menor custo, depois código | Chave de ordenação (pessoas decrescente, custo crescente, código crescente) | A e B empatam em 60 pessoas. A vem antes por custar menos |

## Leitura trecho a trecho

Todos os nove trechos da seção 3 foram lidos. O exemplo X da seção 4 ficou de fora, como o desafio pede.

| Trecho | Proposta | O que diz | Uso no JSON |
| --- | --- | --- | --- |
| 01 | A | Versão final. R$ 2,4 mil, 4 dias úteis, até 60 pessoas | Fonte dos três campos. R$ 2,4 mil gravado como 2400 |
| 02 | B | Versão preliminar, substituída pelo 03 | Não usado |
| 03 | B | Versão final. R$ 2.500, 3 dias úteis, 60 pessoas | Fonte dos três campos |
| 04 | C | Versão final. R$ 3.100, 2 dias úteis, 90 pessoas | Fonte dos três campos |
| 05 | D | Versão final. R$ 2.200, 80 pessoas, prazo ainda não informado | Fonte de custo e pessoas. Prazo null |
| 06 | D | Complemento. 2 dias úteis para a nota fiscal, entrega em aberto | Não usado, porque não informa o prazo de entrega |
| 07 | E | Versão final. R$ 1.800, 6 dias úteis, até 70 pessoas | Fonte dos três campos |
| 08 | F | Versão final. R$ 3.000, 5 dias úteis, 50 pessoas | Fonte dos três campos |
| 09 | G | Versão final. Doação para 20 pessoas, 5 dias úteis, custo total R$ 0 | Fonte dos três campos. Custo gravado como 0 |

## Resultado e por que A ficou em primeiro

| Posição | Proposta | Custo (R$) | Prazo (dias úteis) | Pessoas |
| --- | --- | --- | --- | --- |
| 1 | A | 2.400 | 4 | 60 |
| 2 | B | 2.500 | 3 | 60 |
| 3 | F | 3.000 | 5 | 50 |
| 4 | G | 0 | 5 | 20 |

A ficou em primeiro porque, entre as aprovadas, atende o maior número de pessoas (60), empatada com B. No desempate vem primeiro a mais barata, e A custa R$ 2.400 contra R$ 2.500 de B.

C e D atendem mais gente (90 e 80), mas não entram na lista. C passa do limite de custo e D não tem prazo de entrega informado. A G é gratuita, mas atende só 20 pessoas, e o critério principal é o número de pessoas, não o custo.
