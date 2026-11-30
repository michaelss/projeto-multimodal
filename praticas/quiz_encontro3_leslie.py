"""Entrega do Encontro 3: identificação, Trabalho Orientado, quiz e reflexão sobre a interface.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro3.py
As perguntas estão em praticas/QUIZ3.md.
"""

ALUNO = "Lesliê Cardoso da Silva"            # seu nome completo
MATRICULA = ""        # opcional

# Trabalho Orientado: o tema (pode ter mudado desde o Encontro 2) e a interface que você imagina.
TEMA_TRABALHO = (
    "Desenvolvimento de um assistente multimodal para análise de chamados técnicos, capaz de interpretar descrições textuais, "
    "imagens de erros e documentos técnicos, auxiliando na identificação de problemas e na recomendação de procedimentos de suporte."
)
INTERFACE = (
    "O usuário envia descrições de chamados, imagens de erros, PDFs ou perguntas por voz e recebe uma análise técnica com possíveis causas e procedimentos de resolução."
)

RESPOSTAS = {
    1: "b", # quando  não envia o necessario modelo não consegue responder perguntas anteriores
    2: "c", # aumenta progressivamento o numeros de tokens processados enviando o historico
    3: "a", # pode ocorrer que num resumo não incorpore uma informação que pode não ser recuperável quando uma estratégia não for completa
    4: "a", # gr.Interface simplifica a criação de interfaces e já gr.Blocks oferece maior flexibilidade na organização, eventos e fluxo
    5: "d",  # gr.ChatInterface gerencia o histórico associado à sessão e o disponibiliza à função responsável por responder às mensagens
    6: "c", #  yield permite que uma função geradora entregue resultados intermediários que pode proporcionar uma atualização progressiva da interface.
    7: "b",  #Informações interpretadas pelo sistema permite que o usuário identifique possíveis pontos de melhoria de maneria que possa calibrar
    8: "a", # uma variável global compartilhada no mesmo processo da aplicação não oferece isolamento adequado entre as sessões dos usuários.
    9: "b", # O st.session_state pode manter o estado associado à sessão sendo oposto em variavel comum.
    10: "c", # Gradio permite disponibilizar funções associadas a eventos para consumo programático, sem que seja necessário implementar manualmente um servidor REST separado.
    11: "b", # validação estrutural não garante que os dados extraídos sejam verdadeiros, como tambpem garante que todas as regras de negócio sejam cabalmente cuumpridas
}

# Prática 4: qual estratégia de memória você usaria no seu Trabalho Orientado, e por quê? (custo e o que precisa ser lembrado)
ESTRATEGIA_MEMORIA = (
    "Completa. O assistente precisa guardar tudo o que já passou na conversa — como documentos, "
    "imagens e respostas anteriores — para conseguir responder dentro do contexto. Nos testes da Prática 4, "
    "essa estratégia foi a mais eficiente para lembrar as informações iniciais, embora tenha consumido bem mais tokens no total. "
    "A ideia aqui é priorizar a continuidade do assunto em diálogos curtos, ciente de que, "
    "se a conversa se estender demais, teremos que limitar esse acúmulo de histórico."
)


if __name__ == "__main__":
    faltando = [q for q, r in RESPOSTAS.items() if str(r).strip().lower() not in ("a", "b", "c", "d")]
    print("Aluno:", ALUNO or "NOME NÃO PREENCHIDO")
    print("Tema do Trabalho Orientado:", TEMA_TRABALHO or "AINDA NÃO DEFINIDO")
    print("Interface imaginada:", INTERFACE or "FALTANDO")
    print("Respostas:", {q: str(r).strip().lower() for q, r in RESPOSTAS.items()})
    print("Estratégia de memória:", "preenchida" if ESTRATEGIA_MEMORIA.strip() else "FALTANDO")
    if faltando:
        print("Atenção, perguntas sem resposta válida:", faltando)
    elif ALUNO and INTERFACE.strip() and ESTRATEGIA_MEMORIA.strip():
        print("Entrega completa. Envie o link do seu repositório (ou o .zip, sem .env e sem .venv) pelo portal.")
