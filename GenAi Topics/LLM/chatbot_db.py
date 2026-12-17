import pymysql

connection_obj = pymysql.connect(
    user='root',
    password='root',
    host='localhost',
    port=3306
    
)
print(connection_obj)
connection_obj.cursor()
cursor_obj=connection_obj.cursor()
print(cursor_obj)

# cursor_obj.execute("show databases")

# for i in cursor_obj:
#     print(i)

# cursor_obj.execute("create database bot_history_db")
# print("Database created")

# 1st way of creating the  table

# cursor_obj.execute("""
# CREATE TABLE bot_history_db.chatHistory (
#     ID INT AUTO_INCREMENT PRIMARY KEY,
#     User_Question TEXT,
#     Bot_Response TEXT
# )
# """)

# print("Table created successfully")

connection_obj.commit()