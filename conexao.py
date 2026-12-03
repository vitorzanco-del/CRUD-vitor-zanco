#pelo que entendi aqui vai se conectar com o mysql
import mysql.connector

# Aqui criamos uma função que faz a conexão com o nosso banco de dados.
# Pelo que entendi, ela permite que o sistema acesse as informações salvas no MySQL.
def conectar():
    return mysql.connector.connect(
        host="localhost",       #endereço do servidor MYSQL
        user="root",   #Usuário do banco de dados
        password="root@root",       #senha do MYSQL (ALTERE DE HOUVER)
        database="achados_perdidos"    #Nome do banco criado no Módulo 2
    )