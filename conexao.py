conexão.py

#pelo que entendi aqui vai se conectar com o mysql
import mysql.connector

#se conecta com o banco pelo que entendi ele tambem modifica o banco 
def conectar():
    return mysql.connector.connect(
  host="localhost",       #endereço do servidor MYSQL
  user="root",   #Usuário do banco de dados
  password="root@root",       #senha do MYSQL (ALTERE DE HOUVER)
  database="achados_perdidos"    #Nome do banco criado no Módulo 2
    )