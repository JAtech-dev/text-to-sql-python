import streamlit as st
from llm import gerar_sql
from database import executar_query, validar_sql

st.title("Consulta Fácil 🗣️➡️🗄️")
st.write("Faça uma pergunta em português sobre os dados de clientes, produtos e vendas.")

pergunta = st.text_input("Sua pergunta:", placeholder="Ex: Quais são os 5 produtos mais caros?")

if st.button("Consultar"):
    if pergunta:
        with st.spinner("Gerando a consulta..."):
            try:
                sql_gerado = gerar_sql(pergunta)
                
                if sql_gerado == "INVALIDA":
                    st.error("Não foi possível transformar sua pergunta em uma consulta SQL válida. Tente reformular.")
                else:
                    st.subheader("Query gerada pela IA:")
                    st.code(sql_gerado, language="sql")
                    
                    # Validação de segurança
                    seguro, mensagem = validar_sql(sql_gerado)
                    if not seguro:
                        st.error(f"Query bloqueada por segurança: {mensagem}")
                    else:
                        st.success("Query validada. Executando...")
                        colunas, resultados = executar_query(sql_gerado)
                        
                        if colunas:
                            st.subheader("Resultado:")
                            dados = [dict(zip(colunas, linha)) for linha in resultados]
                            st.dataframe(dados, use_container_width=True)
                        else:
                            st.error(f"Erro ao executar a query: {resultados}")
            except Exception as e:
                st.error(f"Ocorreu um erro: {e}")
    else:
        st.warning("Por favor, digite uma pergunta.")