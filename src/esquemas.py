"""Esquemas Pydantic: o contrato da resposta do modelo (Encontro 2, bloco 2.1).

Cada classe vira um JSON Schema com Classe.model_json_schema() e é enviada ao provedor.
Na volta, Classe.model_validate(...) confere os campos e os tipos.
Campos "X | None" permitem que o modelo diga "não encontrei" (null), em vez de inventar.
"""
import re

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator, model_validator


# Nomes alternativos aceitos na leitura (validation_alias). Sem o JSON Schema (níveis 2 e 3 do cliente), o modelo
# às vezes escolhe outro nome de chave, como "items" ou "preco". Sem os aliases, o Pydantic ignoraria a chave
# desconhecida e a lista de itens viria vazia, sem nenhum erro. O nome principal continua sendo o primeiro.
class Item(BaseModel):
    model_config = ConfigDict(extra="forbid")   # chave desconhecida = erro de validação (nada some em silêncio)

    descricao: str = Field(description="descrição do produto, como aparece no cupom",
                           validation_alias=AliasChoices("descricao", "descrição", "produto", "nome"))
    valor: float | None = Field(description="valor total da linha do item em reais, número com ponto decimal",
                                validation_alias=AliasChoices("valor", "preco", "preço", "valor_item", "total"))

    @model_validator(mode="before")
    @classmethod
    def aceitar_texto_do_item(cls, valor):
        """Converte respostas antigas que devolveram itens como strings em objetos."""
        if isinstance(valor, str):
            return {"descricao": valor, "valor": None}
        if isinstance(valor, dict):
            dados = {re.sub(r"[:\s]+$", "", str(chave)).strip(): conteudo for chave, conteudo in valor.items()}
            return dados
        return valor

    @field_validator("valor", mode="before")
    @classmethod
    def normalizar_valor(cls, valor):
        if isinstance(valor, str):
            texto = valor.strip().replace(" ", "")
            if "," in texto:
                texto = texto.replace(".", "").replace(",", ".")
            return texto or None
        return valor


class NotaFiscal(BaseModel):
    # extra="forbid": se o modelo inventar uma chave (ex.: "itens_com_valor"), a validação falha e o cliente
    # devolve o erro ao modelo pedindo a correção (src/cliente.py), em vez de aceitar a nota sem itens.
    model_config = ConfigDict(extra="forbid")

    emitente: str | None = Field(description="nome do estabelecimento, como aparece no topo")
    data: str | None = Field(description="data da compra no formato DD/MM/AAAA, sem a hora")
    valor_total: float | None = Field(description="valor total em reais, número com ponto decimal")
    qtde_total_itens: int | None = Field(default=None, description="quantidade total de itens informada no rodapé como Qtde. Total de Itens")
    itens: list[Item] = Field(default_factory=list, description="todos os itens comprados, na ordem do cupom",
                              validation_alias=AliasChoices("itens", "items", "produtos"))

    @field_validator("data", mode="before")
    @classmethod
    def normalizar_data(cls, valor):
        """Aceita a data em formatos comuns e devolve sempre DD/MM/AAAA.

        Modelos às vezes devolvem a data com a hora ("06/01/2022 12:12:39"), no formato ISO ("2022-01-06")
        ou com outro separador ("06.01.2022"). O validador do Pydantic corrige o formato antes da validação;
        o conteúdo (se a data existe e faz sentido) continua sendo conferido em src/validacao.py.
        """
        if valor is None:
            return None
        texto = str(valor).strip()
        br = re.search(r"(\d{1,2})[/.\-](\d{1,2})[/.\-](\d{2,4})", texto)
        iso = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", texto)
        if iso:
            ano, mes, dia = iso.groups()
        elif br:
            dia, mes, ano = br.groups()
            if len(ano) == 2:
                ano = "20" + ano
        else:
            return None   # nada parecido com uma data (ex.: "data-nota-fiscal"): vira null e vai para revisão humana
        return f"{int(dia):02d}/{int(mes):02d}/{ano}"

    @model_validator(mode="before")
    @classmethod
    def normalizar_chaves(cls, valor):
        """Aceita nomes de campos usados por respostas textuais anteriores."""
        if not isinstance(valor, dict):
            return valor
        dados = {
            re.sub(r"[:\s]+$", "", str(chave)).strip(): conteudo
            for chave, conteudo in valor.items()
        }

        if "," in dados:
            dados["emitente"] = dados.pop(",")

        aliases = {
            "emitente": ("emitente", " Emitente", "Emitente", ""),
            "data": ("data", "Data", " data", "data_buy", "data_formatada", "data_formatado", "data da compra"),
            "valor_total": ("valor_total", " Valor_total", "Valor Total", "valor total", "valor_total_centavos", "Valor_total_centavos", "valor_total_formatado", "valor_total_formatada"),
            "qtde_total_itens": ("qtde_total_itens", "Qtde. Total de Itens", "Quantidade total de itens", "qtde_total", "quantidade_total_itens", "quantidade_total_itens_formatada", "qtde_total_itens_formatada", "qtde_total_itens_formatado"),
            "itens": ("itens", "Itens", " produtos", "itens_catalogo", "itens_formatados", "itens_formatadas", "itens da compra"),
        }
        for campo, nomes in aliases.items():
            if campo not in dados:
                for nome in nomes:
                    if nome in dados:
                        dados[campo] = dados[nome]
                        break

        # Resolução flexível por substring para chaves com sufixos arbitrários do modelo
        for chave, conteudo in list(dados.items()):
            c = chave.lower().replace("_", "").replace(".", "").replace(" ", "")
            if "emitente" not in dados and ("emitente" in c or "loja" in c or "estabelecimento" in c):
                dados["emitente"] = conteudo
            elif "qtde_total_itens" not in dados and ("qtd" in c or "quantidade" in c):
                dados["qtde_total_itens"] = conteudo
            elif "itens" not in dados and isinstance(conteudo, list) and (c.startswith("item") or c.startswith("iten") or "produto" in c):
                dados["itens"] = conteudo
            elif "valor_total" not in dados and ("valortotal" in c or ("total" in c and "qtd" not in c)):
                dados["valor_total"] = conteudo
            elif "data" not in dados and "data" in c:
                dados["data"] = conteudo
        return dados

    @field_validator("qtde_total_itens", mode="before")
    @classmethod
    def normalizar_qtde_total_itens(cls, valor):
        if isinstance(valor, str):
            match = re.search(r"\d+", valor)
            if match:
                return int(match.group())
            return None
        if isinstance(valor, float):
            return int(valor)
        return valor

    @model_validator(mode="after")
    def remover_repeticao_final(self):
        """Remove blocos repetidos e loops de itens que o modelo possa gerar no final da lista."""
        itens = self.itens
        quantidade_original = len(itens)
        repetiu_bloco = False

        mudou = True
        while mudou:
            mudou = False
            n = len(itens)
            for k in range(n // 2, 0, -1):
                bloco_atual = [(item.descricao, item.valor) for item in itens[-k:]]
                bloco_anterior = [(item.descricao, item.valor) for item in itens[-2 * k : -k]]
                if bloco_atual == bloco_anterior:
                    itens = itens[:-k]
                    repetiu_bloco = True
                    mudou = True
                    break

        self.itens = itens
        quantidade_extraida = len(self.itens)

        # Só ajusta qtde_total_itens se ela estava vazia ou se era exatamente igual à lista inflada por repetição
        if repetiu_bloco and (self.qtde_total_itens == quantidade_original or self.qtde_total_itens is None):
            self.qtde_total_itens = quantidade_extraida

        return self

    @field_validator("valor_total", mode="before")
    @classmethod
    def normalizar_valor_total(cls, valor):
        if isinstance(valor, str):
            texto = valor.strip().replace(" ", "")
            if "," in texto:
                texto = texto.replace(".", "").replace(",", ".")
            return texto or None
        return valor
