# LOTE

O LOTE é um analisador léxico em Python para uma mini-linguagem fictícia de controle de estoque. O trabalho aplica autômatos finitos determinísticos ao reconhecimento de identificadores e números e demonstra a minimização do AFD numérico por refinamento de partições.

Trabalho de Linguagens Formais e Autômatos Finitos (LFAF), no 6º período do Bacharelado em Ciência da Computação do Centro Universitário Maurício de Nassau de Maceió (UNINASSAU Maceió), com o Prof. Anderlan Henrique Batista Siqueira.

Os documentos finais estão na pasta `entrega/`. [Relatório técnico](entrega/relatorio.pdf) e [apresentação Beamer](entrega/apresentacao.pdf).

## Mini-linguagem

Uma entrada de exemplo é `entrada cadeira = 5;`. O scanner lê o arquivo `.lote` em UTF-8 e produz, em ordem, uma palavra reservada, um identificador, um operador de atribuição, um inteiro e um delimitador. Cada token inclui o lexema e sua posição inicial. A seção [Regras de varredura](#regras-de-varredura) descreve as demais categorias e o tratamento de erros.

## Executar no terminal

Use Python 3.12. O scanner e os testes usam apenas a biblioteca padrão. No PowerShell, execute os comandos na raiz do projeto.

```powershell
py -3.12 -X utf8 scanner.py exemplos/valido.lote
py -3.12 -X utf8 scanner.py exemplos/invalido.lote
```

Em sistemas sem o launcher `py`, use `python3.12` no lugar de `py -3.12`. Salve a entrada com extensão .lote e em UTF-8 sem BOM. A extensão pode estar em maiúsculas.

O arquivo válido produz 27 tokens. Na segunda linha, `entrada cadeira = 5;` produz cinco tokens, começando nas colunas 1, 9, 17, 19 e 20. O arquivo inválido produz nove tokens e dois diagnósticos. A primeira linha contém `12.` e a segunda contém `@`, ambos na coluna 16.

Os tokens vão para a saída padrão e os diagnósticos para a saída de erro. No PowerShell, consulte `$LASTEXITCODE` logo após a execução.

| Status | Significado |
| --- | --- |
| 0 | Leitura e análise sem diagnósticos léxicos |
| 1 | Pelo menos um erro léxico |
| 2 | Erro de argumento, leitura ou codificação |

## Executar os testes

Na raiz do projeto, execute o comando abaixo. A suíte usa `unittest` e cobre os AFDs e a interface de terminal.

```powershell
py -3.12 -B -m unittest discover -s tests -v
```

## Regras de varredura

- O scanner lê o maior lexema válido na posição atual. Um identificador começa com letra ASCII ou sublinhado e pode continuar com dígitos ASCII. As palavras `item`, `entrada`, `saida` e `preco` são reservadas quando o lexema inteiro é igual a uma delas, com distinção de maiúsculas e minúsculas.
- Inteiros têm um ou mais dígitos. Decimais acrescentam um ponto seguido por um ou mais dígitos. O sinal em `-12` é um operador separado. Os símbolos unitários são `+`, `-`, `*`, `/`, `=` e `;`.
- Se os dígitos forem seguidos de ponto sem dígito depois, o scanner consome o trecho como erro de decimal incompleto. Um ponto solto ou outro caractere inválido é diagnosticado individualmente. A análise continua após cada erro.
- Linha e coluna começam em 1. Espaço e tabulação horizontal ocupam uma coluna por caractere. As quebras LF, CRLF e CR iniciam nova linha. Outros caracteres de espaçamento, como o espaço não separável, geram diagnóstico.
- O escopo é léxico. Por exemplo, `item = 12abc` produz quatro tokens. A validação de comandos, o cálculo de expressões e a atualização de estoque ficam a cargo de etapas posteriores.

## Arquivos

| Caminho | Conteúdo |
| --- | --- |
| `scanner.py` | Scanner, tabelas dos AFDs e interface de terminal |
| `tests/test_scanner.py` | Testes unitários, comparação com expressões regulares e testes do terminal |
| `exemplos/` | Entradas para a demonstração |
| `latex/relatorio.tex` | Relatório técnico |
| `latex/apresentacao.tex` | Slides Beamer |
| `latex/diagramas.tex` | Diagramas TikZ compartilhados |
| `latex/identificacao.tex` | Dados acadêmicos editáveis usados nos dois documentos |
| `entrega/` | PDFs do relatório e dos slides |
| `roteiro_apresentacao.md` | Roteiro de defesa de 12 min 40 s |
| `VERIFICACAO.md` | Conformidade com o enunciado e registro dos resultados |

## Recompilar o relatório e os slides

A identificação usada nos dois documentos fica em `latex/identificacao.tex`. Compile a partir da raiz para que o LaTeX localize os diagramas e o trecho de código Python. As fontes precisam dos pacotes que aparecem em seus preâmbulos. Os comandos gravam os PDFs em `entrega/`.

Com Tectonic 0.17.0, execute os comandos abaixo.

```powershell
tectonic --format latex.fmt -Z search-path=. --outdir entrega latex/relatorio.tex
tectonic --format latex.fmt -Z search-path=. --outdir entrega latex/apresentacao.tex
```

Em uma distribuição TeX Live ou MiKTeX com `latexmk`, aplique os comandos abaixo. O `latexmk` repete a compilação para resolver as referências.

```powershell
latexmk -pdf -halt-on-error -outdir=entrega latex/relatorio.tex
latexmk -pdf -halt-on-error -outdir=entrega latex/apresentacao.tex
```
