# Registro do uso de assistentes de IA

Aluno: Marcelo Ribeiro de Oliveira Mello.

## Etapa no Copilot realizada em 11/11/2026

Após autorização do aluno para controlar o VS Code, o Codex encaminhou os
pedidos abaixo ao GitHub Copilot, modelo Copilot Fusion (`mai-code-1.1-flash`),
no modo agente Autopilot da interface disponível. A revisão técnica das
alterações e a execução dos testes foram feitas pelo Codex; o aluno deve
revisar o material antes do envio. Não se atribui ao aluno uma revisão que
ele ainda não declarou ter realizado.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 11/11/2026 | GitHub Copilot, agente Autopilot, operado pelo Codex com autorização do aluno | Explicar chamar_modelo, cache, Pydantic, registro de uso, retentativa com jitter e provedor reserva, lendo somente AGENTS.md e src/cliente.py, sem alterar arquivos. | Leu os dois arquivos indicados e concluiu a explicação, sem executar terminal. | A interface atual oferecia modos Interactive, Plan e Autopilot; o pedido de explicação foi feito sem edição no modo agente disponível, em vez de registrar falsamente um uso do modo Ask. |
| 11/11/2026 | GitHub Copilot, agente Autopilot, operado pelo Codex com autorização do aluno | Acrescentar revisão humana para notas sem itens ou com item de valor None, preservar as regras existentes, atualizar as docstrings e criar três testes locais. | Alterou somente src/validacao.py e tests/test_validacao.py; usou mensagens em português e preservou as validações anteriores. | O Codex revisou o código e executou os seis testes do projeto, todos aprovados, antes de clicar em Keep All Edits. Não foi necessária correção adicional no código proposto. O Copilot não executou o script: essa verificação ficou a cargo do Codex. |
| 29/11/2026 | GitHub Copilot (Agent) | Adicionar verificação da quantidade total de itens em relação aos itens extraídos | Incluí `qtde_total_itens` no esquema Pydantic, a validação de divergência em `src/validacao.py`, o campo no prompt e a documentação da prática | A prática foi executada; a revisão humana foi acionada porque a nota de exemplo não informou a quantidade no formato esperado |

| 29/11/2026 | GitHub Copilot (Agent) | Corrigir o erro Pydantic ao processar nf3 | Tornei campos ausentes opcionais, normalizei respostas e valores brasileiros e tornei a extração de JSON tolerante a texto malformado | A execução nf3 não lança mais `ValidationError` nem `JSONDecodeError`; respostas vazias ou incompletas seguem para revisão humana |
| 29/11/2026 | GitHub Copilot (Agent) | Corrigir repetição de itens e valor incorreto de qtde_total_itens na nf2 | Aprimorei o validador Pydantic para remover repetições de blocos/sufixos ao final da lista e sincronizar qtde_total_itens; ajustei o prompt para instruir parada ao final dos produtos e leitura exata da linha do rodapé | A execução da nf2 agora traz exatamente os 13 itens e qtde_total_itens=13 sem repetições no final |
| 29/11/2026 | GitHub Copilot (Agent) | Evitar fixação de 13 itens e ler quantidades reais de nf1 (18), nf2 (13) e nf3 (25) | Removi menção de número fixo de exemplo no prompt de extração e tornei a normalização de chaves flexível para variações com sufixos geradas pelo modelo local | Todas as notas agora extraem suas quantidades reais individuais (18 em nf1, 13 em nf2 e 25 em nf3) no rodapé |
| 29/11/2026 | GitHub Copilot (Agent) | Adicionar exibição de custo estimado em dólares no Passo 1 de p5a_gradio_do_zero.py | Integrei a função `custo` de `src/uso.py` ao `contar` e adicionei o campo `gr.Textbox(label="Custo estimado (US$)")` nas saídas do Gradio | Testei o cálculo e a exibição do custo com o texto de exemplo |
| 29/11/2026 | GitHub Copilot (Agent) | Corrigir WinError 10061 ao executar demo_app_como_api.py | Tratei a falha de conexão inicial quando o servidor não está ativo, iniciando o app localmente em segundo plano com prevent_thread_lock=True ou exibindo instruções claras | O script agora roda de forma autônoma sem exigir iniciar outro terminal manualmente antes |

Motivo da regra escolhida: a extração da nota fornecida pelo aluno retornou
o total, mas deixou o valor de um item como null. A implementação anterior
permitia aprovação automática nesse caso. Ao reaplicar a regra nova ao mesmo
JSON real, a decisão passou a revisão humana por valor de item ausente.

Arquivos desta etapa:

- `src/validacao.py`: regra nova de itens incompletos, criada pelo Copilot.
- `tests/test_validacao.py`: três casos criados pelo Copilot, executados pelo Codex.
- `.gitignore`: adição de `test-input/`, preservando as exclusões anteriores.
- `dados/exemplos/nota_notebook_anonimizada.png`: imagem derivada localmente do PDF fornecido, após remoção das regiões de identificação e revisão visual.
- `RESULTADOS_ENCONTRO2.md` e `GUIA_ATIVIDADE.md`: atualização do resultado e da forma de reproduzir o teste.
- `REGISTRO_IA.md`: registro da intervenção real do Copilot e da participação do Codex.

O PDF original e suas prévias locais não foram enviados ao Groq. Foi enviada
somente a imagem anonimizada. O original permanece em `test-input/` e os
intermediários em `dados/privados/`, excluídos do pacote de entrega.

A repetição da Prática 1 após a alteração foi executada pelo Codex no
terminal, usando a imagem anonimizada. O cliente demonstrou recusa do
primeiro formato, descida para JSON, erro 429 e espera de 309 segundos
indicada pelo provedor. Após a retentativa, a chamada terminou com sucesso:
o total e o valor do item foram R$ 3.254,07, com 2.338 tokens de entrada e
102 de saída. As regras permitiram seguir automaticamente, mas a descrição
do produto ainda estava parcialmente incorreta. Essa limitação foi
registrada no relatório, sem atribuir ao esquema ou à regra uma garantia
de exatidão que eles não oferecem.

## Histórico das etapas anteriores

As menções a pendências abaixo registram o estado em cada etapa anterior.
O estado atualizado está na seção acima e no relatório de resultados.

O Trabalho Orientado pede o registro transparente e crítico do uso de assistentes de IA. Acrescente uma linha a cada uso relevante.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 11/11/2026 | Codex (agente) | Ajudar a preparar o projeto da atividade e adotar o tema Processamento de NFEs. | Extraiu o ZIP, leu AGENTS.md, preparou o ambiente e o arquivo local de configuração e sugeriu respostas comentadas ao quiz e uma descrição do tema. | Revisão pelo aluno pendente. A justificativa da Prática 3 depende dos resultados reais; esta linha não substitui o uso do GitHub Copilot na Prática 1. |

Arquivos preparados pelo Codex nesta etapa:

- `.env`: cópia local de `.env.example`, para configuração da chave pelo aluno.
- `.vscode/settings.json`: indica o interpretador Python do ambiente `.venv`.
- `praticas/quiz_encontro2.py`: identificação do aluno, proposta de tema e respostas comentadas para revisão; justificativa ainda pendente.
- `GUIA_ATIVIDADE.md`: comandos de execução e pedidos sugeridos para a etapa no Copilot.
- `REGISTRO_IA.md`: registra esta assistência sem atribuí-la ao Copilot.

Verificação inicial: o quiz mostra o nome e as oito respostas e informa que
a justificativa da Prática 3 está faltando. A Prática 0 encontra `.env`,
confirma sua exclusão no `.gitignore` e interrompe a execução porque a chave
ainda não foi cadastrada. Nenhuma chamada a um modelo foi realizada nesta etapa.

Instalação concluída: `pip check` não encontrou dependências incompatíveis,
e as bibliotecas foram importadas com sucesso. Foi gerado localmente
`dados/exemplos/cupom_exemplo.png`, com total conhecido de R$ 42,90,
para uso na Prática 1. Isso não representa uma extração feita pelo modelo.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 11/11/2026 | Codex (agente) | Executar as práticas após salvar a chave fornecida pelo professor. | Executou a primeira chamada e a extração do cupom; identificou uma resposta fora do esquema na Prática 2, reforçou o contrato de saída no cliente e distinguiu falhas de validação nos registros. Validou a correção com três testes locais e uma execução completa da Prática 2. | O aluno ainda deve revisar os resultados e as alterações. A extração inicial retornou a data como null e foi encaminhada à revisão humana. Não foi feito uso do Copilot nesta intervenção. |

Arquivos alterados nesta intervenção:

- `src/cliente.py`: inclui o esquema também na mensagem de sistema, especifica campos na raiz e registra `erro_validacao` com os tokens efetivamente consumidos antes de rejeitar uma resposta inválida. Não preenche campos ausentes nem aceita silenciosamente um objeto fora do contrato.
- `tests/test_cliente.py`: verifica resposta válida com null, rejeição de um objeto envoltório e rejeição de JSON incompleto, sem chamadas à API.
- `logs/uso.csv`: recebeu os registros reais das chamadas. Na execução inicial anterior à correção, a chamada `p2_768px` de `2026-11-11T22:01:18` foi registrada como `ok` pelo código original, embora tenha falhado no Pydantic. Essa ocorrência deve ser considerada falha de validação na análise dos resultados.

Verificação: os três testes locais passaram. Após a correção, a Prática 2
retornou R$ 42,90 nas três resoluções, com 1.826 tokens de entrada em cada uma.
As alterações foram baseadas também na documentação oficial do provedor:
https://console.groq.com/docs/structured-outputs.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 11/11/2026 | Codex (agente) | Comparar os prompts e preparar a análise da atividade com os resultados reais. | Executou as nove chamadas da Prática 3 e sugeriu C: 9/9 campos e 1.790 tokens de entrada por chamada, frente a A com 9/9 e 1.826 tokens e B com 8/9 e 3.160 tokens. Identificou que os limites de 768 e 1024 px enviavam a mesma imagem de 600 × 686 px. | O aluno ainda precisa revisar a justificativa e executar a etapa exigida no Copilot e o teste com cupom próprio. O controle da janela foi interrompido pelo usuário; nenhuma ação no Copilot foi concluída. |

Arquivos atualizados para esta análise:

- `praticas/quiz_encontro2.py`: justificativa sugerida a partir da execução real da Prática 3, com as limitações da amostra e do custo das marcas visuais.
- `RESULTADOS_ENCONTRO2.md`: resultados medidos, origem fictícia dos cupons, erro observado, correção, projeção de custo e pendências.
- `GUIA_ATIVIDADE.md`: atualização do estado do preenchimento do quiz.
- `REGISTRO_IA.md`: identificação transparente desta intervenção.

Verificação: `quiz_encontro2.py` exibiu o nome completo, o tema, as oito
respostas e a justificativa preenchida. Isso não substitui as práticas ainda
pendentes, mesmo que o verificador imprima "Entrega completa".

Teste de estresse concluído: os oito pedidos adicionais foram respondidos
pelo Groq, com latência média de 24,49 segundos. Não apareceram mensagens de
429/jitter do laço do projeto e não houve troca de provedor, pois não havia
reserva configurada. Essas limitações constam no relatório.

Correção transparente do histórico: o status da chamada `p2_768px` de
`2026-11-11T22:01:18`, comprovadamente rejeitada pelo Pydantic, passou de
`ok` para `erro_validacao` em `logs/uso.csv`. Horário, tokens e custo foram
mantidos; a versão anterior foi preservada em
`logs/uso_antes_correcao_historica.csv`.

Verificação local de segredos: a chave cadastrada não foi encontrada nos
arquivos de código, documentos ou logs analisados, excluindo o próprio `.env`.
Nenhum ZIP de entrega foi produzido nesta etapa, pois ainda faltam a foto
própria e a intervenção exigida no Copilot.

## Etapa do Encontro 3 realizada em 25/11/2026

O pedido desta etapa foi feito ao Grok, no agente desta sessão, com autorização
do aluno. Não foi o GitHub Copilot. O aluno deve revisar antes do envio.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 25/11/2026 | Grok, agente, a pedido do aluno para a Prática 5A | Aplicar uma melhoria de `praticas/p5a_gradio_do_zero.py`: no passo 1, mostrar também o custo de entrada em US$ com `src/uso.custo`, sem mudar os passos 2 e 3. | Acrescentou o terceiro retorno em `contar` e o `gr.Textbox` correspondente, usando o preço do provedor configurado. Não alterou ChatInterface nem Blocks. | A solução comentada foi seguida. O custo usa a aproximação de 4 caracteres por token que o próprio passo já usava; não é o tokenizador do provedor. |

Arquivos desta etapa:

- `praticas/p5a_gradio_do_zero.py`: melhoria 1, custo de entrada no passo 1.
- `praticas/quiz_encontro3.py`: nome, tema, interface, quiz e estratégia de memória.
- `prompts/assistente_v1.md`: prompt do assistente no domínio de cupom e DANFE.
- `app/assistente.py`: exemplos e texto da tela alinhados a esse domínio.

Um print de outro aluno foi descartado e não entra no registro nem nos
dados do projeto. As práticas deste encontro usam os exemplos do próprio
repositório e a nota anonimizada já existente em `dados/exemplos/`.
