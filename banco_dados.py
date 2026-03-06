import sqlite3

def criar_banco():
    """Cria o arquivo do banco e a tabela se não existirem."""
    conexao = sqlite3.connect('wallet.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL,
            data TEXT NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()

def adicionar_transacao(descricao, valor, categoria, data):
    """Salva uma nova linha na tabela do banco."""
    conexao = sqlite3.connect('wallet.db')
    cursor = conexao.cursor()
    comando_sql = "INSERT INTO transacoes (descricao, valor, categoria, data) VALUES (?, ?, ?, ?)"
    cursor.execute(comando_sql, (descricao, valor, categoria, data))
    conexao.commit()
    conexao.close()
    print(f"\nSucesso: '{descricao}' registrado!")

def listar_transacoes():
    """Busca todas as informações salvas no banco."""
    conexao = sqlite3.connect('wallet.db')
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM transacoes")
    dados = cursor.fetchall()
    conexao.close()
    return dados

def calcular_saldo():
    """Soma todos os valores para dar o saldo total."""
    conexao = sqlite3.connect('wallet.db')
    cursor = conexao.cursor()
    cursor.execute("SELECT SUM(valor) FROM transacoes")
    resultado = cursor.fetchone()[0]
    conexao.close()
    return resultado if resultado else 0.0

def remover_transacao(id_transacao):
    """Remove um registro do banco usando o ID como referência."""
    conexao = sqlite3.connect('wallet.db')
    cursor = conexao.cursor()
    comando_sql = "DELETE FROM transacoes WHERE id = ?"
    cursor.execute(comando_sql, (id_transacao,))
    conexao.commit()
    conexao.close()
    print(f"\nRegistro com ID {id_transacao} removido com sucesso!")

if __name__ == "__main__":
    criar_banco()
