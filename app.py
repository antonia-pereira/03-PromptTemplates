import os
import gradio as gr

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


# =========================
# 1. CARREGA A CHAVE DA API
# =========================

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "A chave OPENAI_API_KEY não foi encontrada no arquivo .env."
    )


# =========================
# 2. CRIA O MODELO DE IA
# =========================

modelo = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=api_key
)


# =========================
# 3. CRIA O PROMPT TEMPLATE
# =========================

template = PromptTemplate(
    input_variables=[
        "produto",
        "cor",
        "material",
        "estilo"
    ],
    template="""
Você é especialista em moda e e-commerce.

Crie uma descrição comercial atraente para o seguinte produto:

Produto: {produto}
Cor: {cor}
Material: {material}
Estilo: {estilo}

A descrição deve destacar:
- os diferenciais do produto;
- seu estilo;
- possíveis ocasiões de uso;
- benefícios para o cliente.

Escreva de forma clara, elegante e comercial.
"""
)


# =========================
# 4. CRIA A CHAIN
# =========================

chain = template | modelo


# =========================
# 5. FUNÇÃO PRINCIPAL
# =========================

def gerar_descricao(produto, cor, material, estilo):

    resposta = chain.invoke(
        {
            "produto": produto,
            "cor": cor,
            "material": material,
            "estilo": estilo
        }
    )

    return resposta.content


# =========================
# 6. INTERFACE GRADIO
# =========================

interface = gr.Interface(
    fn=gerar_descricao,

    inputs=[
        gr.Textbox(label="Produto"),
        gr.Textbox(label="Cor"),
        gr.Textbox(label="Material"),
        gr.Textbox(label="Estilo")
    ],

    outputs=gr.Textbox(
        label="Descrição gerada",
        lines=12
    ),

    title="VisualSeller Fashion — Prompt Templates",

    description=(
        "Informe os dados do produto. "
        "O sistema utiliza PromptTemplate + LangChain + OpenAI "
        "para gerar uma descrição comercial."
    )
)


# =========================
# 7. INICIA A APLICAÇÃO
# =========================

if __name__ == "__main__":
    interface.launch()