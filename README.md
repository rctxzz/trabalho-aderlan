# LOTE — Analisador Léxico para uma Mini-Linguagem de Controle de Estoque

## Sobre o projeto

O LOTE é um scanner em Python para uma mini-linguagem fictícia de controle de estoque, desenvolvido na disciplina de Linguagens Formais e Autômatos Finitos. O trabalho usa autômatos finitos determinísticos (AFDs) para reconhecer identificadores e números. O relatório demonstra a minimização do AFD numérico por refinamento de partições.

## Funcionamento

- Um identificador começa com letra ASCII ou sublinhado. Os caracteres seguintes também podem ser dígitos ASCII. A comparação do lexema inteiro com `item`, `entrada`, `saida` e `preco` distingue as palavras reservadas dos demais identificadores.
- O scanner reconhece inteiros e decimais. Um decimal exige pelo menos um dígito em cada lado do ponto. Em `-12`, o sinal é um operador separado do inteiro.
- Os símbolos `+`, `-`, `*` e `/` são operadores aritméticos. `=` é o operador de atribuição, e `;` é o delimitador.
- A varredura seleciona a correspondência mais longa. Quando falta um dígito após o ponto, como em `12.`, o scanner emite um diagnóstico para o decimal incompleto e continua. Outros caracteres inválidos são diagnosticados individualmente.

Cada token registra sua categoria, o lexema e a posição inicial, com linha e coluna começando em 1. Espaços, tabulações horizontais e quebras de linha são ignorados. O projeto cobre a análise léxica. A validação sintática e a execução de operações de estoque pertencem a etapas posteriores.

## Exemplo de utilização

A segunda linha de [valido.lote](exemplos/valido.lote) contém a entrada abaixo.

```text
entrada cadeira = 5;
```

A execução do arquivo produz este trecho.

```text
PALAVRA_RESERVADA   | entrada | linha 2 | coluna 1
IDENTIFICADOR       | cadeira | linha 2 | coluna 9
ATRIBUICAO          | = | linha 2 | coluna 17
INTEIRO             | 5 | linha 2 | coluna 19
DELIMITADOR         | ; | linha 2 | coluna 20
```

## Organização do projeto

| Caminho | Conteúdo |
| --- | --- |
| [scanner.py](scanner.py) | Interface de terminal e tabelas dos AFDs |
| [Iniciar_LOTE.bat](Iniciar_LOTE.bat) e [lote_gui.py](lote_gui.py) | Iniciador para Windows e interface Tkinter |
| [exemplos/](exemplos/) | Entradas válidas e inválidas em formato .lote |
| [tests/](tests/) | Testes do scanner e da interface de terminal |
| [latex/](latex/) | Fontes LaTeX, identificação acadêmica e diagramas TikZ |
| [entrega/](entrega/) | PDFs do relatório e da apresentação |

## Demonstração interativa

No Windows, abra `Iniciar_LOTE.bat` com dois cliques. Digite ou cole uma ou mais linhas no editor e clique em **Analisar**. A janela mostra o total, os tokens e os diagnósticos com linha e coluna. Use **Limpar** para recomeçar. Os quatro botões carregam um arquivo válido, um caso com `@`, um decimal incompleto e o identificador `entrada12`. Clique em **Analisar** após carregar um exemplo.

O iniciador procura Python 3.11 ou superior com Tkinter. Python 3.12 é a versão usada nos testes. Para abrir por comando, execute `py -3.12 lote_gui.py` na raiz do projeto.

## Execução pelo terminal

Use Python 3.12. O scanner e os testes usam a biblioteca padrão. Execute os comandos na raiz do projeto.

```powershell
py -3.12 -X utf8 scanner.py exemplos/valido.lote
py -3.12 -X utf8 scanner.py exemplos/invalido.lote
```

Em sistemas sem o launcher `py`, substitua `py -3.12` por `python3.12`. Salve as entradas com extensão `.lote` e codificação UTF-8 sem BOM.

Os tokens são enviados à saída padrão e os diagnósticos à saída de erro. O status é `0` para leitura sem erros léxicos, `1` para pelo menos um diagnóstico léxico e `2` para erro de argumento, leitura ou codificação.

## Testes

A suíte `unittest` cobre categorias, posições, recuperação de erros e execução pelo terminal. Também compara as tabelas dos AFDs com as expressões regulares.

```powershell
py -3.12 -B -m unittest discover -s tests -v
```

## Documentação

- [Relatório técnico](entrega/relatorio.pdf)
- [Apresentação em LaTeX Beamer](entrega/apresentacao.pdf)

Para recompilar com Tectonic 0.17.0, rode os comandos abaixo na raiz do projeto. As fontes usam os diagramas compartilhados e leem trechos de `scanner.py`.

```powershell
tectonic --format latex.fmt -Z search-path=. --outdir entrega latex/relatorio.tex
tectonic --format latex.fmt -Z search-path=. --outdir entrega latex/apresentacao.tex
```

Em uma distribuição TeX Live ou MiKTeX com `latexmk`, use os comandos abaixo.

```powershell
latexmk -pdf -halt-on-error -outdir=entrega latex/relatorio.tex
latexmk -pdf -halt-on-error -outdir=entrega latex/apresentacao.tex
```

## Contexto acadêmico

- **Instituição** — Centro Universitário Maurício de Nassau de Maceió (UNINASSAU Maceió)
- **Curso** — Bacharelado em Ciência da Computação
- **Disciplina** — Linguagens Formais e Autômatos Finitos
- **Professor** — Anderlan Henrique Batista Siqueira
- **Ano** — 2026
