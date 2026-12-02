# Roteiro de defesa do LOTE

Defesa de Linguagens Formais e Autômatos Finitos (LFAF), com o Prof. Anderlan Henrique Batista Siqueira, na UNINASSAU Maceió. O tempo planejado é de **12 min 40 s**, incluindo a ida ao terminal e a volta aos slides. Abra o terminal na raiz do projeto e deixe os dois comandos da demonstração no histórico.

| Slide | Duração | O que explicar |
| --- | --- | --- |
| 1 · LOTE | 0:35 | Apresente o projeto como a etapa de análise léxica de uma linguagem fictícia de estoque. |
| 2 · Equipe | 0:30 | Apresente o grupo e situe o trabalho na proposta O Compilador Mínimo. |
| 3 · Da linha de código aos tokens | 1:00 | Leia `entrada cadeira = 5;`. Aponte o lexema `entrada`, sua categoria de palavra reservada e a posição linha 1, coluna 1. |
| 4 · Regras do vocabulário | 1:00 | Use `entrada12` para mostrar por que a comparação com as reservadas acontece após a leitura do lexema. Use `12.50` para mostrar por que a varredura continua além do primeiro estado final. Separe o operador do inteiro em `-12`. |
| 5 · AFD de identificadores | 1:15 | Defina a tupla e as classes de entrada. A seta externa indica o estado inicial. O círculo duplo marca aceitação. Simule `mesa_02` e aponte a transição que rejeita um dígito no início. |
| 6 · AFD de inteiros e decimais | 1:15 | Siga os estados de `12.50` indicados no slide. Se a leitura terminar em `p`, falta um dígito. Mostre que um segundo ponto após a parte fracionária leva de `d` a `m`. |
| 7 · Minimização | 1:35 | Comece pela divisão entre finais e não finais. Em passos sucessivos, um dígito isola `m`, o ponto separa `i` de `d` e um dígito separa `q0` de `p`. Simule `.0` a partir de `i` e `d`. Todos os estados são alcançáveis e ficam em blocos unitários ao final. |
| 8 · Derivação de 007 | 0:45 | Mostre o `S` que permanece após os dois primeiros dígitos. A última produção encerra a cadeia. Leia as folhas da árvore da esquerda para a direita. |
| 9 · Percurso em Python | 1:10 | Mostre a consulta à tabela e a pausa antes de entrar em `m`. O próximo caractere fica para a rotina principal. O estado em que o percurso para determina a categoria numérica ou o diagnóstico. |
| 10 · Demonstração | 2:00 | Execute os dois arquivos e compare a posição de `399.90` com as dos dois diagnósticos. Mostre que o scanner alcança o delimitador e o `5` depois dos erros. |
| 11 · Testes | 0:55 | Cite os 24 testes e a comparação das expressões com os AFDs em cadeias de até cinco caracteres. A equivalência geral decorre das transições demonstradas no relatório. |
| 12 · Conclusão | 0:40 | Retome a classificação dos tokens e a minimalidade do AFD. Use `item = 12abc` para mostrar onde começaria a validação sintática. |
| **Total** | **12:40** | |

## Demonstração

```powershell
py -3.12 -X utf8 scanner.py exemplos/valido.lote
$LASTEXITCODE
py -3.12 -X utf8 scanner.py exemplos/invalido.lote
$LASTEXITCODE
```

No primeiro arquivo, localize `DECIMAL`, `399.90`, linha 4, coluna 17. O status é 0 e o arquivo produz 27 tokens. No segundo, localize o decimal incompleto `12.` na linha 1, coluna 16, e o caractere `@` na linha 2, coluna 16. O status é 1 e ainda são listados nove tokens. O terminal ou um redirecionamento pode exibir tokens e diagnósticos em blocos, pois o programa usa saídas distintas.

Se houver tempo, rode `py -3.12 -B -m unittest discover -s tests -v` e mostre o resumo. Os slides 10 e 11 contêm os resultados para consulta durante a demonstração.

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
