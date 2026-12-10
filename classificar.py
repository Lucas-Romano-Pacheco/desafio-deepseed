"""Classifica as propostas de propostas.json segundo as regras do desafio.

Regras:
- Proposta com custo, prazo ou pessoas igual a null fica fora por falta de dado.
- Aprovada se custo <= R$ 3.000 e prazo <= 5 dias uteis.
- Aprovadas ordenadas por pessoas (desc), custo (asc) e id (asc).

Uso: python classificar.py [arquivo.json]   (padrao: propostas.json na mesma pasta)
"""
import json
import os
import sys

CUSTO_MAX = 3000
PRAZO_MAX = 5
CAMPOS = [
    ("custo_reais", "custo"),
    ("prazo_dias_uteis", "prazo de entrega"),
    ("pessoas", "numero de pessoas"),
]


def formatar_reais(valor):
    texto = f"{valor:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return f"R$ {texto}"


def avaliar(proposta):
    """Retorna a lista de motivos de reprovacao (vazia se aprovada)."""
    faltando = [nome for campo, nome in CAMPOS if proposta.get(campo) is None]
    if faltando:
        return ["falta dado: " + ", ".join(faltando) + " nao informado"]
    motivos = []
    if proposta["custo_reais"] > CUSTO_MAX:
        motivos.append(
            f"custo {formatar_reais(proposta['custo_reais'])} acima do limite de {formatar_reais(CUSTO_MAX)}"
        )
    if proposta["prazo_dias_uteis"] > PRAZO_MAX:
        motivos.append(
            f"prazo de {proposta['prazo_dias_uteis']} dias uteis acima do limite de {PRAZO_MAX}"
        )
    return motivos


def classificar(propostas):
    aprovadas, reprovadas = [], []
    for p in propostas:
        motivos = avaliar(p)
        if motivos:
            reprovadas.append((p, motivos))
        else:
            aprovadas.append(p)
    aprovadas.sort(key=lambda p: (-p["pessoas"], p["custo_reais"], p["id"]))
    reprovadas.sort(key=lambda item: item[0]["id"])
    return aprovadas, reprovadas


def main():
    pasta = os.path.dirname(os.path.abspath(__file__))
    caminho = sys.argv[1] if len(sys.argv) > 1 else os.path.join(pasta, "propostas.json")
    with open(caminho, encoding="utf-8") as f:
        propostas = json.load(f)

    aprovadas, reprovadas = classificar(propostas)

    print("Propostas aprovadas (em ordem):")
    if not aprovadas:
        print("  nenhuma")
    for i, p in enumerate(aprovadas, 1):
        print(
            f"  {i}. {p['id']} | custo {formatar_reais(p['custo_reais'])} | "
            f"prazo {p['prazo_dias_uteis']} dias uteis | {p['pessoas']} pessoas"
        )

    print()
    print("Propostas fora da classificacao:")
    if not reprovadas:
        print("  nenhuma")
    for p, motivos in reprovadas:
        print(f"  {p['id']}: " + "; ".join(motivos))


if __name__ == "__main__":
    main()
