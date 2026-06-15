from __future__ import annotations

import argparse
import itertools
import math
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt


Edge = tuple[str, str]


@dataclass(frozen=True)
class IteracaoGulosa:
    passo: int
    vertice: str
    grau: int
    arestas_cobertas: tuple[Edge, ...]
    arestas_restantes: int


@dataclass(frozen=True)
class ResultadoCobertura:
    cobertura: tuple[str, ...]
    iteracoes: tuple[IteracaoGulosa, ...]


def normalizar_aresta(u: str, v: str) -> Edge:
    if u == v:
        raise ValueError("Lacos nao sao usados nesta implementacao.")
    return tuple(sorted((u, v)))


def normalizar_arestas(arestas: Iterable[Edge]) -> set[Edge]:
    return {normalizar_aresta(u, v) for u, v in arestas}


def vertices_do_grafo(arestas: Iterable[Edge]) -> list[str]:
    vertices = {v for aresta in arestas for v in aresta}
    return sorted(vertices)


def calcular_graus(arestas_restantes: set[Edge]) -> dict[str, int]:
    graus: dict[str, int] = {}
    for u, v in arestas_restantes:
        graus[u] = graus.get(u, 0) + 1
        graus[v] = graus.get(v, 0) + 1
    return graus


def cobertura_gulosa_por_maior_grau(arestas: Iterable[Edge]) -> ResultadoCobertura:
    """Heuristica gulosa descrita no artigo: escolhe o maior grau atual."""
    restantes = normalizar_arestas(arestas)
    cobertura: list[str] = []
    iteracoes: list[IteracaoGulosa] = []
    passo = 1

    while restantes:
        graus = calcular_graus(restantes)
        vertice, grau = max(graus.items(), key=lambda item: (item[1], item[0]))
        cobertas = sorted(edge for edge in restantes if vertice in edge)
        restantes.difference_update(cobertas)
        cobertura.append(vertice)
        iteracoes.append(
            IteracaoGulosa(
                passo=passo,
                vertice=vertice,
                grau=grau,
                arestas_cobertas=tuple(cobertas),
                arestas_restantes=len(restantes),
            )
        )
        passo += 1

    return ResultadoCobertura(tuple(cobertura), tuple(iteracoes))


def eh_cobertura(cobertura: Iterable[str], arestas: Iterable[Edge]) -> bool:
    conjunto = set(cobertura)
    return all(u in conjunto or v in conjunto for u, v in normalizar_arestas(arestas))


def cobertura_exata_forca_bruta(arestas: Iterable[Edge]) -> tuple[str, ...]:
    """Baseline exato para grafos pequenos. Tem custo exponencial."""
    arestas_norm = normalizar_arestas(arestas)
    vertices = vertices_do_grafo(arestas_norm)

    for tamanho in range(len(vertices) + 1):
        for subconjunto in itertools.combinations(vertices, tamanho):
            if eh_cobertura(subconjunto, arestas_norm):
                return tuple(subconjunto)

    return tuple()


def grafo_exemplo_artigo() -> set[Edge]:
    """Grafo didatico inspirado na sequencia de selecao mostrada no artigo."""
    return normalizar_arestas(
        [
            ("a", "b"),
            ("a", "d"),
            ("a", "g"),
            ("b", "e"),
            ("c", "e"),
            ("c", "f"),
            ("c", "g"),
            ("d", "e"),
            ("d", "h"),
            ("e", "f"),
            ("e", "h"),
            ("f", "i"),
            ("g", "i"),
            ("h", "i"),
        ]
    )


def grafo_contraexemplo_guloso() -> set[Edge]:
    """Exemplo pequeno em que a heuristica gulosa pode nao ser otima."""
    return normalizar_arestas(
        [
            ("a", "b"),
            ("a", "d"),
            ("c", "d"),
            ("c", "e"),
            ("g", "i"),
        ]
    )


def grafo_aleatorio(vertices: int, probabilidade: float, semente: int) -> set[Edge]:
    rng = random.Random(semente)
    nomes = [chr(ord("a") + i) for i in range(vertices)]
    arestas: set[Edge] = set()
    for i, u in enumerate(nomes):
        for v in nomes[i + 1 :]:
            if rng.random() < probabilidade:
                arestas.add(normalizar_aresta(u, v))
    return arestas


def salvar_visualizacao(
    arestas: Iterable[Edge],
    cobertura: Iterable[str],
    caminho: Path,
    titulo: str,
) -> None:
    arestas_norm = sorted(normalizar_arestas(arestas))
    vertices = vertices_do_grafo(arestas_norm)
    cobertura_set = set(cobertura)
    caminho.parent.mkdir(parents=True, exist_ok=True)

    raio = 1.0
    posicoes: dict[str, tuple[float, float]] = {}
    for indice, vertice in enumerate(vertices):
        angulo = 2 * math.pi * indice / max(1, len(vertices))
        posicoes[vertice] = (raio * math.cos(angulo), raio * math.sin(angulo))

    plt.figure(figsize=(8, 6))
    for u, v in arestas_norm:
        x0, y0 = posicoes[u]
        x1, y1 = posicoes[v]
        plt.plot([x0, x1], [y0, y1], color="#68717a", linewidth=1.8, zorder=1)

    for vertice in vertices:
        x, y = posicoes[vertice]
        selecionado = vertice in cobertura_set
        plt.scatter(
            [x],
            [y],
            s=700 if selecionado else 520,
            color="#d95f02" if selecionado else "#f1f5f9",
            edgecolor="#1f2937",
            linewidth=1.5,
            zorder=2,
        )
        plt.text(
            x,
            y,
            vertice,
            ha="center",
            va="center",
            fontsize=13,
            fontweight="bold",
            color="white" if selecionado else "#111827",
            zorder=3,
        )

    plt.title(titulo)
    plt.axis("equal")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(caminho, dpi=160)
    plt.close()


def imprimir_relatorio(arestas: set[Edge], resultado: ResultadoCobertura) -> None:
    print("Vertices:", ", ".join(vertices_do_grafo(arestas)))
    print("Arestas:", ", ".join(f"{u}-{v}" for u, v in sorted(arestas)))
    print()
    print("Iteracoes do algoritmo guloso:")
    for it in resultado.iteracoes:
        cobertas = ", ".join(f"{u}-{v}" for u, v in it.arestas_cobertas)
        print(
            f"{it.passo}. escolhe {it.vertice} "
            f"(grau {it.grau}); cobre [{cobertas}]; "
            f"restam {it.arestas_restantes} arestas"
        )
    print()
    print("Cobertura gulosa:", ", ".join(resultado.cobertura))
    print("Tamanho guloso:", len(resultado.cobertura))
    print("Cobre todas as arestas:", eh_cobertura(resultado.cobertura, arestas))

    if len(vertices_do_grafo(arestas)) <= 16:
        otima = cobertura_exata_forca_bruta(arestas)
        print("Cobertura otima por forca bruta:", ", ".join(otima))
        print("Tamanho otimo:", len(otima))
        print("Diferenca guloso - otimo:", len(resultado.cobertura) - len(otima))


def escolher_grafo(args: argparse.Namespace) -> set[Edge]:
    if args.exemplo == "artigo":
        return grafo_exemplo_artigo()
    if args.exemplo == "contraexemplo":
        return grafo_contraexemplo_guloso()
    return grafo_aleatorio(args.vertices, args.probabilidade, args.semente)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Implementacao gulosa aproximada para o problema de cobertura de vertices."
    )
    parser.add_argument(
        "--exemplo",
        choices=["artigo", "contraexemplo", "aleatorio"],
        default="artigo",
        help="Grafo usado na demonstracao.",
    )
    parser.add_argument("--vertices", type=int, default=10, help="Numero de vertices do grafo aleatorio.")
    parser.add_argument(
        "--probabilidade",
        type=float,
        default=0.28,
        help="Probabilidade de cada aresta no grafo aleatorio.",
    )
    parser.add_argument("--semente", type=int, default=7, help="Semente do grafo aleatorio.")
    parser.add_argument(
        "--saida",
        type=Path,
        default=Path("resultados") / "demo_vertex_cover.png",
        help="Caminho da imagem de saida.",
    )
    args = parser.parse_args()

    arestas = escolher_grafo(args)
    if not arestas:
        raise SystemExit("O grafo nao possui arestas. Ajuste os parametros.")

    resultado = cobertura_gulosa_por_maior_grau(arestas)
    imprimir_relatorio(arestas, resultado)
    salvar_visualizacao(
        arestas,
        resultado.cobertura,
        args.saida,
        "Cobertura de vertices: vertices escolhidos pelo metodo guloso",
    )
    print("Visualizacao salva em:", args.saida)


if __name__ == "__main__":
    main()
