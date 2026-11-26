"""Entrega do Encontro 3: identificação, Trabalho Orientado, quiz e reflexão sobre a interface.

Preencha os campos abaixo e rode:
    python praticas/quiz_encontro3.py
As perguntas estão em praticas/QUIZ3.md.
"""

ALUNO = "Marcelo Ribeiro de Oliveira Mello"            # seu nome completo
MATRICULA = ""        # opcional

# Trabalho Orientado: o tema (pode ter mudado desde o Encontro 2) e a interface que você imagina.
TEMA_TRABALHO = (
    "Protótipo para processamento de notas fiscais eletrônicas (NF-e) a partir de "
    "imagens ou PDFs do DANFE, com extração de campos em JSON validado e regras "
    "de negócio para encaminhar inconsistências à revisão humana."
)
INTERFACE = (
    "A pessoa envia a foto ou o PDF do cupom ou do DANFE e pode perguntar em texto ou voz; "
    "a tela devolve a imagem como foi enviada, o JSON validado e se a nota segue ou vai "
    "para revisão humana, com o custo de cada resposta."
)

RESPOSTAS = {
    1: "b",   # a segunda chamada saiu sem histórico e sem a imagem
    2: "c",   # cada pergunta reenvia todas as anteriores: 1 + 2 + 3 + ...
    3: "a",   # o resumo só guarda o que foi dito; a data estava só na imagem
    4: "a",   # Interface gera a tela da função; Blocks monta o layout e os eventos
    5: "d",   # o ChatInterface guarda o histórico e o entrega à função
    6: "c",   # yield do texto acumulado a cada pedaço
    7: "b",   # mostrar a transcrição, a imagem e o documento antes de confiar
    8: "a",   # variável global é compartilhada entre todos os usuários
    9: "b",   # o script inteiro reexecuta; o valor tem de ficar em session_state
    10: "c",  # Gradio: evento com api_name vira endpoint
    11: "b",  # output_type=NotaFiscal devolve o objeto e pede correção se o formato falhar
}

# Prática 4: qual estratégia de memória você usaria no seu Trabalho Orientado, e por quê? (custo e o que precisa ser lembrado)
ESTRATEGIA_MEMORIA = (
    "Na extração de cada documento uso nenhuma: a nota é uma pergunta independente. "
    "Na Prática 4, nenhuma gastou 3.193 tokens de entrada no roteiro e, na pergunta 5, "
    "não soube o nome nem a data. Na conversa de revisão uso resumo. A memória completa "
    "lembrou Cantina Dona Rosa Ltda e a data 07/11/2026, mas somou 11.464 tokens e "
    "cresceu a cada pergunta (2.075, 2.207, 2.279, 2.373, 2.530). A janela de 2 trocas "
    "ficou em 7.462 tokens e, na pergunta 5, também esqueceu nome e data. O resumo "
    "ficou em 7.658 tokens, com uma chamada extra, lembrou o nome do estabelecimento "
    "e não a data, porque a data só estava na imagem. Por isso emitente, data, itens, "
    "total e a decisão de revisão entram como texto no início da conversa."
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
