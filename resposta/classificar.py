"""Classifica as propostas de propostas.json segundo as regras do desafio.

Regras:
- Proposta com custo, prazo ou pessoas igual a null fica fora por falta de dado.
  Um zero é um valor, não um dado faltante.
- Aprovada se custo <= R$ 3.000 e prazo <= 5 dias úteis (os limites valem).
- Aprovadas ordenadas por pessoas (desc), custo (asc) e código (asc).

Uso:
    python classificar.py                 lê propostas.json na mesma pasta
    python classificar.py outro.json      lê outro arquivo
    python classificar.py --testar        roda os testes embutidos

Usa só a biblioteca padrão do Python 3 e não chama IA.
"""
import json
import os
import sys

CUSTO_MAX = 3000
PRAZO_MAX = 5
CAMPOS = [
    ("custo_reais", "custo"),
    ("prazo_dias_uteis", "prazo de entrega"),
    ("pessoas", "número de pessoas"),
]


class DadosInvalidos(Exception):
    """Erro no conteúdo do JSON, com mensagem pronta para o usuário."""


def formatar_reais(valor):
    texto = f"{valor:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return f"R$ {texto}"


def validar(propostas):
    """Confere a estrutura do JSON antes de classificar."""
    if not isinstance(propostas, list):
        raise DadosInvalidos("o arquivo deve conter uma lista de propostas entre [ ].")
    vistos = set()
    for i, p in enumerate(propostas, 1):
        if not isinstance(p, dict):
            raise DadosInvalidos(f"o item {i} da lista não é um objeto {{ }}.")
        pid = p.get("id")
        if not isinstance(pid, str) or not pid.strip():
            raise DadosInvalidos(f"o item {i} não tem um campo \"id\" com o código da proposta.")
        if pid in vistos:
            raise DadosInvalidos(f"o código \"{pid}\" aparece mais de uma vez.")
        vistos.add(pid)
        for campo, _ in CAMPOS:
            if campo not in p:
                raise DadosInvalidos(
                    f"a proposta {pid} não tem o campo \"{campo}\" "
                    "(use null se o valor não foi informado)."
                )
            valor = p[campo]
            if valor is not None and (
                isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor < 0
            ):
                raise DadosInvalidos(
                    f"a proposta {pid} tem \"{campo}\" = {json.dumps(valor, ensure_ascii=False)}; "
                    "o valor deve ser um número maior ou igual a zero, sem aspas, ou null."
                )


def avaliar(proposta):
    """Retorna a lista de motivos de reprovação (vazia se aprovada)."""
    faltando = [nome for campo, nome in CAMPOS if proposta[campo] is None]
    if faltando:
        return ["falta dado: " + ", ".join(faltando) + " não informado"]
    motivos = []
    if proposta["custo_reais"] > CUSTO_MAX:
        motivos.append(
            f"custo de {formatar_reais(proposta['custo_reais'])} acima do limite de "
            f"{formatar_reais(CUSTO_MAX)}"
        )
    if proposta["prazo_dias_uteis"] > PRAZO_MAX:
        motivos.append(
            f"prazo de {proposta['prazo_dias_uteis']} dias úteis acima do limite de {PRAZO_MAX}"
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


def imprimir(aprovadas, reprovadas):
    print("Propostas aprovadas (em ordem):")
    if not aprovadas:
        print("  nenhuma")
    for i, p in enumerate(aprovadas, 1):
        print(
            f"  {i}. {p['id']} | custo {formatar_reais(p['custo_reais'])} | "
            f"prazo {p['prazo_dias_uteis']} dias úteis | {p['pessoas']} pessoas"
        )
    print()
    print("Propostas fora da classificação:")
    if not reprovadas:
        print("  nenhuma")
    for p, motivos in reprovadas:
        print(f"  {p['id']}: " + "; ".join(motivos))


def carregar(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            propostas = json.load(f)
    except FileNotFoundError:
        raise DadosInvalidos(
            f"arquivo não encontrado: {caminho}. "
            "Coloque o propostas.json na mesma pasta do programa."
        )
    except json.JSONDecodeError as e:
        raise DadosInvalidos(
            f"o arquivo {os.path.basename(caminho)} não é um JSON válido "
            f"(linha {e.lineno}, coluna {e.colno}: {e.msg})."
        )
    validar(propostas)
    return propostas


# ----------------------------------------------------------------------------
# Testes embutidos: python classificar.py --testar
# ----------------------------------------------------------------------------

def _p(pid, custo, prazo, pessoas):
    return {"id": pid, "custo_reais": custo, "prazo_dias_uteis": prazo,
            "pessoas": pessoas, "fontes": {}}


def _classificar_ids(propostas):
    aprovadas, reprovadas = classificar(propostas)
    return [p["id"] for p in aprovadas], [p["id"] for p, _ in reprovadas]


def _validar_resultado(propostas):
    try:
        validar(propostas)
    except DadosInvalidos as e:
        return f"erro: {e}"
    return "aceito"


# (nome, tipo, entrada, esperado). Tipo "classificar" compara (aprovadas, fora);
# tipo "validar" confere se o JSON ruim é recusado com mensagem clara.
TESTES = [
    ("Dados reais do desafio (propostas.json)", "classificar", None,
     (["A", "B", "F", "G"], ["C", "D", "E"])),
    ("Limites exatos valem: R$ 3.000 e 5 dias aprovam", "classificar",
     [_p("X", 3000, 5, 10)], (["X"], [])),
    ("Um real ou um dia acima do limite reprova", "classificar",
     [_p("X", 3001, 5, 10), _p("Y", 3000, 6, 10)], ([], ["X", "Y"])),
    ("Zero é valor: custo 0 e prazo 0 aprovam", "classificar",
     [_p("X", 0, 0, 10)], (["X"], [])),
    ("null em qualquer campo tira a proposta", "classificar",
     [_p("X", None, 1, 10), _p("Y", 1, None, 10), _p("Z", 1, 1, None)],
     ([], ["X", "Y", "Z"])),
    ("Desempate: mais pessoas, depois menor custo, depois código", "classificar",
     [_p("C", 100, 1, 40), _p("B", 0, 1, 40), _p("A", 0, 1, 40), _p("D", 0, 1, 50)],
     (["D", "A", "B", "C"], [])),
    ("Código repetido é recusado", "validar",
     [_p("X", 1, 1, 1), _p("X", 1, 1, 1)], "erro"),
    ("Número entre aspas é recusado", "validar",
     [_p("X", "2400", 1, 1)], "erro"),
]


def _texto(resultado):
    if isinstance(resultado, str):
        return resultado
    aprovadas, fora = resultado
    return (f"aprovadas: {', '.join(aprovadas) or 'nenhuma'} | "
            f"fora: {', '.join(fora) or 'nenhuma'}")


def testar():
    pasta = os.path.dirname(os.path.abspath(__file__))
    falhas = 0
    for nome, tipo, entrada, esperado in TESTES:
        if tipo == "validar":
            obtido = _validar_resultado(entrada)
            ok = obtido.startswith(esperado)
        else:
            if entrada is None:
                entrada = carregar(os.path.join(pasta, "propostas.json"))
            obtido = _classificar_ids(entrada)
            ok = obtido == esperado
        falhas += not ok
        print(f"[{'OK' if ok else 'FALHOU'}] {nome}")
        print(f"    esperado: {_texto(esperado)}")
        print(f"    obtido:   {_texto(obtido)}")
    print()
    print(f"{len(TESTES) - falhas} de {len(TESTES)} testes passaram.")
    return 1 if falhas else 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["--testar"]:
        sys.exit(testar())
    pasta = os.path.dirname(os.path.abspath(__file__))
    caminho = args[0] if args else os.path.join(pasta, "propostas.json")
    try:
        propostas = carregar(caminho)
    except DadosInvalidos as e:
        print(f"Erro: {e}", file=sys.stderr)
        sys.exit(1)
    imprimir(*classificar(propostas))


if __name__ == "__main__":
    main()
