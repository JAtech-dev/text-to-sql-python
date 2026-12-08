# Consulta Fácil: Text-to-SQL com IA 🗣️➡️🗄️

Este projeto permite que qualquer pessoa faça perguntas em português sobre um banco de dados e receba a resposta na hora, sem precisar saber SQL.

## 🔑 Configuração da API (Importante!)
Para rodar este projeto, é necessário ter uma chave de API do Google Gemini.
1. Gere sua chave gratuita no [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Crie um arquivo chamado `.env` na raiz do projeto.
3. Adicione a sua chave dentro dele no formato: `GEMINI_API_KEY=sua_chave_aqui`

*Nota: O arquivo `.env` foi omitido deste repositório por questões de segurança, garantindo que chaves privadas nunca sejam expostas.*

## 💡 O Problema e a Solução
Muitas empresas têm dados valiosos trancados em bancos de dados, mas apenas pessoas técnicas sabem consultá-los. Este projeto resolve isso: ele usa Inteligência Artificial para traduzir perguntas do dia a dia em consultas SQL e retorna os dados em uma interface simples e amigável.

Além disso, o projeto foi desenhado para ser **adaptável**: a estrutura pode ser facilmente alterada para conectar aos dados reais de qualquer empresa (lucros, despesas, métricas de RH, etc.), centralizando informações que antes ficavam soltas.

## 🛡️ Segurança (Diferencial)
Diferente de tutoriais comuns de IA, este projeto conta com **duas camadas de segurança**:
1. **Prompt Engineering:** A IA é instruída a gerar apenas comandos de leitura (`SELECT`).
2. **Validação em Python:** Antes de executar a query, o código em Python valida se ela contém comandos destrutivos (`DROP`, `DELETE`, `UPDATE`), bloqueando qualquer ameaça.

## 🛠️ Tecnologias Utilizadas
- **Python**
- **Streamlit** (Interface Web)
- **Google Gemini API** (Inteligência Artificial)
- **SQLite** (Banco de dados local para testes)
- **Faker** (Geração de dados fictícios para testes)

## 🚀 Como rodar o projeto
1. Clone o repositório.
2. Instale as dependências: `pip install -r requirements.txt`
3. Crie um arquivo `.env` na raiz do projeto e adicione sua chave: `GEMINI_API_KEY=sua_chave_aqui`
4. Crie o banco de dados: `python criar_banco.py`
5. Inicie a interface: `python -m streamlit run app.py`

---
*Projeto desenvolvido para fins de portfólio, demonstrando integração de LLMs, manipulação de bancos de dados e segurança em aplicações de IA.*