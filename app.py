#AQUI é o arquivo principal do meu projeto, onde vai rodar o servidor Flask e vai receber 
# meu index.html e do script.js
from flask import Flask, request, jsonify
#aqui é a conexão do CORS com o meu index.html
#  e com o script.js para que eles possam se comunicar 
from flask_cors import CORS
#aqui vai se conectar com o conexao.py 
from conexao import conectar
#aqui é o flask ele vai criar a API
app = Flask(__name__)
#aqui vai ser onde ele vai ajudar a se comunicar com o index.html e o script.js
CORS(app)

# [R] READ - Listar todos os itens cadastrados
# Aqui vai mostrar todos os itens que estão cadastrados no sistema faz cadastro.
@app.route("/itens", methods=["GET"])
def listar_itens():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
#Busca os itens no banco e mostra primeiro os mais recentes.
    cursor.execute("SELECT * FROM itens ORDER BY ID DESC")
    lista = cursor.fetchall()

    cursor.close()
    conn.close()
#aqui vai retornar todos os itens encontrados.
    return jsonify(lista), 200


# [C] CREATE - Cadastrar um novo item perdido
# Busca todos os itens, começando pelos cadastrados mais recentemente.  
@app.route("/itens", methods=["POST"])
def criar_item():
    dados = request.get_json()

 # Antes de cadastrar, verificamos se o título e o local foram preenchidos.
    if not dados.get("titulo") or not dados.get("local_encontrado"):
        return jsonify({"erro": "Título e local são obrigatórios!"}), 400

    conn = conectar()
    cursor = conn.cursor()
    
 # aqui vai organizar as informações para guardar o novo item no banco de dados.
    sql = """
        INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro)
        VALUES (%s, %s, %s, %s)
    """
    valores = (
        dados["titulo"],
        dados.get("descricao", ""),
        dados["local_encontrado"],
        dados["data_encontro"]
    )

    cursor.execute(sql, valores)
    conn.commit() # Confirma a gravação no banco!

    novo_id = cursor.lastrowid
    cursor.close()
    conn.close()
     # Mostra uma mensagem avisando que o cadastro deu certo.
    return jsonify({"mensagem": "Item cadastrado!", "id": novo_id}), 201


# [U] UPDATE - Registrar a devolução de um item pelo ID
@app.route("/itens/<int:id>/devolver", methods=["PUT"])
def devolver_item(id):
    dados = request.get_json()
    retirado_por = dados.get("retirado_por")
#aqui vai informar o nome de quem retirou o item.
    if not retirado_por:
        return jsonify({"erro": "Informe o nome de quem retirou o item."}), 400

    conn = conectar()   
    cursor = conn.cursor()

#aqui vai atualizar o status do item para "Devolvido" e registrar quem retirou o item.
    sql = """
        UPDATE itens
        SET status = 'Devolvido', retirado_por = %s
        WHERE id = %s
    """
    cursor.execute(sql, (retirado_por, id))
    conn.commit()

    linhas_afetadas = cursor.rowcount
    cursor.close()
    conn.close()

#aqui vai informar um aviso caso deu um problema e não encontrou o item ou se deu certo a devolução do item ele vai informar.
    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado."}), 404
    return jsonify({"mensagem": "Devolução registrada com sucesso!"}), 200

# [D] DELETE - Excluir um registro incorreto pelo ID
#aqui vai remover um item do sistema caso ele tenha sido cadastrado errado ou não seja mais necessário.
@app.route("/itens/<int:id>", methods=["DELETE"])
def deletar_item(id):
    conn = conectar()
    cursor = conn.cursor()
    
  # este comando que vai verificar o id e vai excluir.
    sql = "DELETE FROM itens WHERE id = %s"
    cursor.execute(sql, (id,)) # Atenção à vírgula na tupla de 1 elemento: (id,)
    conn.commit()

    linhas_afetadas = cursor.rowcount
    cursor.close()
    conn.close()

# Se não encontrar o item, avisamos que ele não existe.
    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado."}), 404

  # vai dar uma mensagem confirmando que o item foi removido do sistema.
    return jsonify({"mensagem": "Item removido do sistema."}), 200
    
#aqui vai fazer o sistema funcionar e ficar disponível para uso.
if __name__ == "__main__":
    app.run(debug=True, port=5000)