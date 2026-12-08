import os
from dotenv import load_dotenv
from google import genai

# Carrega a chave do arquivo .env
load_dotenv() 

# Pega a chave do ambiente
API_KEY = os.environ.get("GEMINI_API_KEY")

# Inicializa o cliente da IA
client = genai.Client(api_key=API_KEY)

SCHEMA = """
Tabelas:
- clientes (id, nome, cidade, email)
- produtos (id, nome, categoria, preco)
- vendas (id, cliente_id, produto_id, quantidade, data_venda)
"""

def gerar_sql(pergunta_usuario):
    prompt = f"""
    Você é um especialista em SQL. Com base no schema abaixo, gere APENAS a query SQL (SELECT) que responde à pergunta do usuário.
    Regras:
    - Use apenas comandos SELECT.
    - Nunca gere DELETE, DROP, UPDATE, INSERT ou ALTER.
    - Se a pergunta não puder ser respondida com SELECT, retorne a palavra 'INVALIDA'.
    - Retorne APENAS o código SQL, sem explicações ou markdown.

    Schema:
    {SCHEMA}

    Pergunta: {pergunta_usuario}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",  # Atualizado para o modelo novo
        contents=prompt,
    )
    sql_gerado = response.text.strip()
    return sql_gerado