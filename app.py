from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3

app = Flask(__name__)

# ====== Função para conectar ao banco ======
def conectar_banco():
    conexao = sqlite3.connect('banco.db')
    conexao.row_factory = sqlite3.Row
    return conexao

# ====== Criação da tabela (executa uma vez) ======
def criar_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()

# ====== Rota principal (listar usuários) ======
@app.route('/')
def index():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('SELECT * FROM usuarios')
    usuarios = cursor.fetchall()
    conexao.close()
    return render_template('index.html', usuarios=usuarios)

# ====== Rota para adicionar usuário ======
@app.route('/add', methods=['POST'])
def add_usuario():
    nome = request.form['nome']
    email = request.form['email']
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('INSERT INTO usuarios (nome, email) VALUES (?, ?)', (nome, email))
    conexao.commit()
    conexao.close()
    return redirect(url_for('index'))

# ====== Rota para deletar usuário ======
@app.route('/delete/<int:id>')
def delete_usuario(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM usuarios WHERE id = ?', (id,))
    conexao.commit()
    conexao.close()
    return redirect(url_for('index'))

# ====== Rota API para retornar JSON ======
@app.route('/api/usuarios')
def api_usuarios():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('SELECT * FROM usuarios')
    usuarios = [dict(row) for row in cursor.fetchall()]
    conexao.close()
    return jsonify(usuarios)

# ====== Inicializar ======
if __name__ == '__main__':
    criar_tabela()
    app.run(debug=True)
