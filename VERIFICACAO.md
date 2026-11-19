# Verificação de conformidade

O projeto foi conferido com as duas páginas do [enunciado oficial](Requisitos%20do%20trabalho.pdf), incluindo a tabela de avaliação. A aplicação escolhida é o scanner para uma mini-linguagem.

## Requisitos atendidos

| Critério do enunciado | Peso | Evidência verificada |
| --- | --- | --- |
| Rigor matemático | 25% | O relatório define os dois AFDs pela tupla, com funções totais de transição e estado morto. O refinamento do AFD numérico avança por partições de 2, 3, 4 e 5 blocos. Todos os estados são alcançáveis e há sufixos que distinguem cada par. A gramática regular e a árvore derivam `007`. |
| Modelagem e clareza | 25% | As classes `A, D, P, X`, os estados, os diagramas e as tabelas do Python correspondem. O scanner reconhece palavras reservadas, identificadores, inteiros, decimais e operadores aritméticos, além da atribuição e do delimitador definidos no projeto. O diagrama numérico indica que as transições omitidas vão para o estado morto. |
| Qualidade do LaTeX | 25% | O relatório usa `article`, `amsmath`, TikZ e `listings`, com um trecho lido diretamente de `scanner.py`. A apresentação usa `beamer` e reaproveita os diagramas vetoriais. Os dois PDFs foram compilados com Tectonic 0.17.0 e as cinco páginas do relatório e os onze slides foram renderizados e inspecionados. A compilação final ficou sem erros e sem avisos de caixas transbordando. |
| Apresentação oral | 25% | O roteiro proposto totaliza 12 min 15 s, inclui a demonstração com os dois arquivos e oferece perguntas para ensaio sobre AFD, minimização, diagnóstico e sintaxe. A apresentação oral será feita pela equipe. |

## Resultados registrados

- `py -3.12 -B -m unittest discover -s tests -v` executado em Python 3.12.10. Os 24 testes passaram.
- Um dos testes comparou as tabelas dos AFDs com as expressões regulares de identificadores, inteiros e decimais em 37.449 cadeias de amostra. A revisão adicional recalculou as partições e verificou a alcançabilidade e os sufixos de distinção a partir das tabelas do Python.

| Exemplo executado | Tokens | Diagnósticos | Status |
| --- | ---: | ---: | ---: |
| `exemplos/valido.lote` | 27 | 0 | 0 |
| `exemplos/invalido.lote` | 9 | 2 | 1 |

O recorte do terminal no relatório foi comparado à execução do exemplo válido. No exemplo inválido, o decimal incompleto `12.` está na linha 1, coluna 16, e o caractere `@` está na linha 2, coluna 16.

## Pendências da equipe e limites

- [ ] Preencher os nomes dos integrantes, da instituição e do(a) docente em `latex/identificacao.tex` e recompilar ambos os PDFs.
- [ ] Ensaiar a defesa e cronometrar a duração real com a demonstração no equipamento que será usado. O tempo registrado no roteiro é uma estimativa.

O programa analisa o arquivo em UTF-8 e mantém seu conteúdo em memória. A validação sintática, a avaliação de expressões e a execução de operações de estoque ficam fora da etapa léxica.
