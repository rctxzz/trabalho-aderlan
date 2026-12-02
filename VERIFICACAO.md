# Verificação de conformidade

Revisão de 2 de dezembro de 2026. Conferência com as duas páginas do [enunciado oficial](Requisitos%20do%20trabalho.pdf), incluindo a rubrica. O trabalho é de Linguagens Formais e Autômatos Finitos (LFAF), com o Prof. Anderlan Henrique Batista Siqueira, no 6º período de Ciência da Computação da UNINASSAU Maceió.

## Critérios da avaliação

| Critério | Peso | Evidência verificada |
| --- | ---: | --- |
| Rigor matemático | 25% | As tuplas definem os estados iniciais, os finais e as funções totais de transição. O refinamento do AFD numérico produz 2, 3, 4 e 5 blocos. O AFD de identificadores termina com 3 blocos. A gramática regular e as folhas da árvore produzem `007`. |
| Modelagem e clareza | 25% | As 12 transições de identificadores e as 20 transições numéricas coincidem nos diagramas, nas tabelas do relatório e no Python. O diagrama numérico explicita as setas para o estado morto e o laço em `Σ`. Os círculos duplos identificam estados de aceitação. |
| Qualidade do LaTeX | 25% | O relatório usa `article`, `amsmath`, TikZ e `listings`. A apresentação usa `beamer` em 16:9. Os PDFs foram compilados com Tectonic 0.17.0 e as 6 páginas e os 12 slides foram renderizados para inspeção visual. |
| Apresentação oral | 25% | O roteiro acompanha os 12 slides e prevê 12 min 40 s, incluindo a demonstração com os dois arquivos e perguntas para ensaio. |

## Testes e conferência dos resultados

O comando `py -3.12 -B -m unittest discover -s tests -v` passou nos 24 testes em Python 3.12.10. Um deles compara o reconhecimento das tabelas com as expressões regulares de identificadores, inteiros e decimais em 37.449 cadeias de até cinco caracteres.

A conferência adicional recalculou os refinamentos a partir das tabelas do Python e comparou os blocos numéricos aos exibidos no relatório e nos slides. Verificou também a alcançabilidade dos cinco estados numéricos e que cada par pode ser distinguido por pelo menos um destes sufixos: a cadeia vazia, `0`, `.0` e `0.0`.

| Arquivo executado | Tokens | Diagnósticos | Status |
| --- | ---: | ---: | ---: |
| `exemplos/valido.lote` | 27 | 0 | 0 |
| `exemplos/invalido.lote` | 9 | 2 | 1 |

No exemplo válido, `399.90` começa na linha 4, coluna 17. No inválido, `12.` e `@` produzem diagnósticos nas linhas 1 e 2, respectivamente, ambos na coluna 16. A linha adicional `preco mesa_02=12.50;` confirma as cinco colunas do exemplo de segmentação do relatório.

## Inspeção dos PDFs

Foram conferidos o nome completo do docente nas duas capas, os cinco pares de nome e matrícula, os zeros iniciais, a hierarquia de títulos, os rodapés e a legibilidade das tabelas, do código e dos diagramas. A inspeção orientou ajustes no espaçamento de três slides e na largura do trecho de código. A versão final compilou sem erros nem avisos de caixas excedentes.

A duração do roteiro é estimada. O ensaio com o equipamento da defesa cabe à equipe. O scanner cobre a análise léxica. A validação sintática e a execução de operações de estoque são etapas distintas.
