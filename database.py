import sqlite3

def executar_query(sql):
    conn = sqlite3.connect('dados.db')
    cursor = conn.cursor()
    try:
        cursor.execute(sql)
        colunas = [descricao[0] for descricao in cursor.description]
        resultados = cursor.fetchall()
        return colunas, resultados
    except Exception as e:
        return None, str(e)
    finally:
        conn.close()

def validar_sql(sql):
    sql_upper = sql.strip().upper()
    
    # 1. Deve começar com SELECT
    if not sql_upper.startswith("SELECT"):
        return False, "A query não é um SELECT."
    
    # 2. Não deve conter comandos perigosos
    palavras_proibidas = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE", "CREATE"]
    for palavra in palavras_proibidas:
        if palavra in sql_upper:
            return False, f"A query contém o comando proibido: {palavra}"
    
    return True, "Query segura."