# Atividade de PAA - Metodo Guloso

Estudo e implementacao do artigo:

**An Improved Approximate Greedy Algorithm for Vertex Covering**  
Xiaojun Yang, Lin Guo, Lanxiang Li e Feiyu Xiao. MLMI 2022, ACM.  
DOI: <https://doi.org/10.1145/3568199.3568212>

Repositório do projeto: <https://github.com/ViiniDev/Atividade-de-PAA-2>

Este projeto contem o artigo escolhido, o relatorio em LaTeX no template AJCEAM,
uma implementacao em Python do algoritmo guloso aproximado para cobertura de
vertices e uma apresentacao em Beamer.

## Estrutura do projeto

```text
GULOSO/
|-- artigo/
|   |-- artigo-base.pdf
|   `-- link-do-artigo.txt
|-- codigo/
|   |-- requirements.txt
|   |-- vertex_cover_guloso.py
|   `-- resultados/
|-- latex/
|   |-- main.tex
|   |-- trabalho_paa_guloso.tex
|   |-- trabalho_paa_guloso.pdf
|   |-- referencias.bib
|   |-- figuras/
|   `-- arquivos do template AJCEAM
`-- apresentacao/
    |-- slides.tex
    `-- apresentacao_guloso.pdf
```

## Sobre a implementacao

O algoritmo implementado segue a estrategia gulosa descrita no artigo:

1. recebe um grafo como conjunto de arestas;
2. calcula o grau atual de cada vertice;
3. escolhe o vertice de maior grau;
4. adiciona esse vertice na cobertura;
5. remove todas as arestas cobertas por ele;
6. repete ate nao restar aresta descoberta.

O programa tambem inclui uma busca exata por forca bruta para grafos pequenos.
Ela serve apenas para comparacao, pois seu custo e exponencial.

## Requisitos

- Python 3.10 ou superior;
- `matplotlib`.

As dependencias estao em `codigo/requirements.txt`.

## Como executar

No PowerShell:

```powershell
cd E:\PAA\GULOSO\codigo
python -m pip install -r requirements.txt
python vertex_cover_guloso.py
```

Saida esperada:

```text
Cobertura gulosa: e, i, a, c, h
Tamanho guloso: 5
Cobre todas as arestas: True
Cobertura otima por forca bruta: a, c, d, e, i
Tamanho otimo: 5
Visualizacao salva em: resultados\demo_vertex_cover.png
```

## Executar o contraexemplo

```powershell
python vertex_cover_guloso.py --exemplo contraexemplo --saida resultados\contraexemplo_vertex_cover.png
```

Nesse exemplo, o guloso retorna uma cobertura de tamanho 4, enquanto a solucao
otima encontrada por forca bruta tem tamanho 3. Isso demonstra a principal
limitacao do metodo guloso.

## Executar com grafo aleatorio

```powershell
python vertex_cover_guloso.py --exemplo aleatorio --vertices 10 --probabilidade 0.30 --semente 7
```

Parametros principais:

- `--exemplo`: `artigo`, `contraexemplo` ou `aleatorio`;
- `--vertices`: quantidade de vertices no grafo aleatorio;
- `--probabilidade`: probabilidade de criar cada aresta no grafo aleatorio;
- `--semente`: semente para reproduzir o mesmo grafo;
- `--saida`: caminho da imagem gerada.

## Como compilar o relatorio

O PDF final fica em:

```text
latex/trabalho_paa_guloso.pdf
```

Para recompilar manualmente:

```powershell
cd E:\PAA\GULOSO\latex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
bibtex build\main.aux
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
copy build\main.pdf trabalho_paa_guloso.pdf
```

## Como compilar a apresentacao

```powershell
cd E:\PAA\GULOSO\apresentacao
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build slides.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build slides.tex
copy build\slides.pdf apresentacao_guloso.pdf
```
