import sqlite3
from faker import Faker
import random

# Conecta (ou cria) o banco de dados
conn = sqlite3.connect('dados.db')
cursor = conn.cursor()

# Criar as tabelas
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes ( 
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cidade TEXT,
    email TEXT UNIQUE
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    categoria TEXT,
    preco REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    produto_id INTEGER,
    quantidade INTEGER,
    data_venda DATE,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (produto_id) REFERENCES produtos(id)
)
''')

fake = Faker('pt_BR')

# Insere clientes 
for _ in range(20):
    cursor.execute("INSERT INTO clientes (nome, cidade, email) VALUES (?, ?, ?)",
                   (fake.name(), fake.city(), fake.unique.email()))

# Insere produtos 
categorias = ['Eletrônicos', 'Roupas', 'Alimentos', 'Livros', 'Móveis']
for _ in range(15):
    cursor.execute("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)",
                   (fake.word().capitalize(), random.choice(categorias), round(random.uniform(10, 500), 2)))

# Insere pedidos (na tabela pedidos)
for _ in range(30):
    cursor.execute("INSERT INTO pedidos (cliente_id, produto_id, quantidade, data_venda) VALUES (?, ?, ?, ?)",
                   (random.randint(1, 20), random.randint(1, 15), random.randint(1, 5), fake.date_this_year()))

conn.commit()
conn.close()

print("Banco de dados 'dados.db' criado e populado com sucesso!")