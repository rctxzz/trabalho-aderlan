# Roteiro de defesa do LOTE

O tempo planejado é de **12 min 15 s**. Os tempos incluem a troca para o terminal e a volta aos slides. Abra o terminal na raiz do projeto e deixe os dois comandos da demonstração no histórico.

| Slide | Duração | O que explicar |
| --- | --- | --- |
| 1 · LOTE | 0:35 | Apresente o projeto como a etapa de análise léxica de uma linguagem fictícia de estoque. |
| 2 · Análise léxica | 1:00 | Leia uma linha de entrada e aponte a categoria, o lexema e a posição. Em `entrada`, o texto é o lexema e a categoria é palavra reservada. |
| 3 · Vocabulário e fronteiras | 1:00 | Use `entrada12` para mostrar por que a comparação com as reservadas é feita no fim. Use `12.50` para mostrar por que a varredura continua após o primeiro estado final. Separe o operador do inteiro em `-12`. |
| 4 · Identificadores | 1:15 | Defina cada elemento de `M` e as quatro classes de entrada. Mostre que a seta de fora aponta para o estado inicial e o círculo duplo marca aceitação. Simule `mesa_02` e indique para onde iria um dígito no estado inicial. |
| 5 · Inteiros e decimais | 1:20 | Percorra `12.50`. Em 1 chega-se a `i`, em 2 permanece-se em `i`, o ponto leva a `p`, e 5 leva a `d`, onde 0 mantém o estado. Se o texto terminar em `p`, falta um dígito. Mostre as setas para `m`: um segundo ponto em `d` leva a esse estado, e qualquer classe mantém o AFD em `m`. |
| 6 · Minimização | 1:35 | Explique o critério com os blocos do slide. Em passos sucessivos, um dígito isola `m`, o ponto separa `i` de `d` e um dígito separa `q0` de `p`. Dê `.0` como sufixo que distingue `i` de `d`. Todos os estados são alcançáveis e ficam sozinhos no último refinamento. |
| 7 · Gramática dos inteiros | 0:45 | Leia as três aplicações que geram `007`. Cada regra põe um dígito. A diferença entre as duas formas de produção é se sobra um `S` para continuar. A árvore dá a mesma cadeia pelas folhas da esquerda para a direita. |
| 8 · Python | 1:10 | Mostre a consulta à tabela e a pausa antes de entrar no estado morto. O próximo caractere fica para a rotina principal. Explique como o estado final dá a categoria e como o scanner trata `p` e preserva linha e coluna. |
| 9 · Terminal | 2:00 | Execute os dois arquivos e compare um token decimal com os diagnósticos na coluna 16. Mostre que o scanner continua e reconhece o delimitador e o `5`. |
| 10 · Testes | 0:55 | Cite o resultado dos 24 testes. Dê um exemplo de posição multilinha e outro de erro. Explique que a comparação por amostragem usa até cinco caracteres e que a equivalência geral é demonstrada pelas transições no relatório. |
| 11 · Conclusão | 0:40 | Retome as duas entregas técnicas, o reconhecimento dos tokens e o AFD numérico mínimo. Use `item = 12abc` para mostrar a fronteira entre classificação léxica e estrutura de um comando. |
| **Total** | **12:15** | |

## Demonstração

```powershell
py -3.12 -X utf8 scanner.py exemplos/valido.lote
$LASTEXITCODE
py -3.12 -X utf8 scanner.py exemplos/invalido.lote
$LASTEXITCODE
```

No primeiro arquivo, localize `DECIMAL`, `399.90`, linha 4, coluna 17. O status é 0 e o arquivo produz 27 tokens. No segundo, localize o decimal incompleto `12.` na linha 1, coluna 16, e o caractere `@` na linha 2, coluna 16. O status é 1 e ainda são listados nove tokens. O terminal ou um redirecionamento pode exibir tokens e diagnósticos em blocos, pois o programa usa saídas distintas.

Se houver tempo, rode `py -3.12 -B -m unittest discover -s tests -v` e mostre o resumo. Se a demonstração no terminal falhar, os resultados já estão nos slides 9 e 10.

## Perguntas para ensaiar

**O que representam os cinco componentes da tupla?**  
`Q` reúne os estados e `Σ` reúne as classes de entrada. `δ` dá o destino para cada par de estado e classe. O quarto componente é o estado inicial, e `F` reúne os estados de aceitação. Um AFD sempre tem um único destino para cada par, mesmo quando o destino é o estado morto.

**Qual a diferença entre o estado morto e o fim de um token?**  
Ao avaliar um lexema completo no AFD, uma transição para `m` rejeita a cadeia e qualquer continuação. Ao segmentar um arquivo, a rotina verifica essa transição antes de consumir o caractere. Em `5;`, por exemplo, o ponto e vírgula encerraria a tentativa numérica e fica disponível para virar seu próprio token.

**Por que manter tanto o estado inicial quanto o estado após o ponto?**  
Ambos rejeitam a cadeia vazia e aceitam um dígito adicional. O sufixo `0.0` distingue os dois. A partir do inicial, ele forma um decimal. A partir de `p`, o primeiro 0 já leva a `d` e o ponto seguinte leva ao estado morto.

**Por que a partição começa agrupando inteiro e decimal?**  
A prova minimiza a linguagem que é a união de inteiros e decimais. Ambos os estados aceitam a cadeia vazia, por isso começam no mesmo bloco. O sufixo `.0` separa esses estados durante o refinamento. Rotular as categorias na implementação conserva essa separação.

**Por que `12.` tem um diagnóstico só?**  
No AFD, o ponto leva ao estado intermediário `p`. A política do scanner agrupa os dígitos e o ponto num candidato incompleto. A recuperação começa após esse trecho e preserva o caractere seguinte.

**Por que `12abc` se divide em inteiro e identificador?**  
A letra `a` encerra o candidato numérico em `i`. A partir dessa letra começa um identificador válido. Decidir se a sequência de tokens forma um comando é uma questão sintática.

**Por que incluir uma gramática?**  
A gramática regular e a árvore mostram outra forma de descrever os inteiros, conforme a rubrica de rigor matemático. O programa reconhece os tokens pelas transições dos AFDs.
