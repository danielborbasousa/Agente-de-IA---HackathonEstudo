import streamlit as st
import os
from langchain_community.llms import OpenAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

# Carrega variáveis de ambiente do .env
dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path)

# Pega a chave da OpenAI
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("Não foi encontrada a variável OPENAI_API_KEY no .env")

print("OPENAI_API_KEY carregada com sucesso")  # Para teste

# Configuração da página
st.set_page_config(page_title="Agente de IA Hackathon", layout="wide")

st.title("🤖 Agente de IA Hackathon")
st.write("Este é um protótipo simples de agente de IA usando LangChain + Streamlit.")

# Input do usuário
user_input = st.text_input("Digite sua pergunta:", placeholder="Ex: Explique o que é API REST...")

if user_input:
    try:
        # Inicializa modelo LLM usando a chave da OpenAI
        llm = OpenAI(openai_api_key=api_key, temperature=0.7)

        # Cria template de prompt
        template = PromptTemplate(
            input_variables=["pergunta"],
            template="Você é um assistente técnico de IA para Hackathons. Responda de forma clara e detalhada: {pergunta}",
        )
        final_prompt = template.format(pergunta=user_input)
        resposta = llm(final_prompt)

        st.subheader("Resposta da IA:")
        st.write(resposta)
    except Exception as e:
        st.error(f"Erro ao gerar resposta: {e}")
