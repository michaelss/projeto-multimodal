# Resultados do Encontro 3

Aluno: Marcelo Ribeiro de Oliveira Mello.

Prática 4 executada nesta cópia do projeto, com `PROVEDOR=groq` e o modelo de visão de `src/config.py`. Cupom fictício gerado pelo próprio script: Cantina Dona Rosa Ltda, 07/11/2026.

Tokens de entrada por pergunta:

| Pergunta | nenhuma | completa | janela | resumo |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2075 | 2075 | 2075 | 2075 |
| 2 | 271 | 2207 | 2207 | 2207 |
| 3 | 281 | 2279 | 2279 | 2279 |
| 4 | 285 | 2373 | 437 | 471 |
| 5 | 281 | 2530 | 464 | 626 |
| Total | 3193 | 11464 | 7462 | 7658 |

Pergunta 5, o que cada estratégia ainda lembrava:

- nenhuma: não informou nome nem data. Pediu o documento de novo.
- completa: Cantina Dona Rosa Ltda e data 07/11/2026.
- janela: não informou nome nem data. O começo já tinha saído da janela de 2 trocas.
- resumo: lembrou Cantina Dona Rosa Ltda e não a data. Houve 1 chamada extra de resumo. A data estava só na imagem, e o resumo só guarda o que foi dito.

Escolha registrada em `praticas/quiz_encontro3.py`: nenhuma na extração de cada nota; resumo na conversa de revisão, com o JSON validado escrito no texto.
