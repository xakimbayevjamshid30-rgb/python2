# 1 import psycopg2

# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True

# cursor.execute("""
#        CREATE TABLE subjects(
#            id SERIAL PRIMARY KEY,
#            name VARCHAR(100)
#                )
# """)
# print("Ishladi")
# cursor.execute("""
#     CREATE TABLE talabalar (
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)


# cursor.execute("""
#     CREATE TABLE enrollments (
#         id SERIAL PRIMARY KEY,
#         subject VARCHAR(100)
#     )
# """)

# print("Ishladi")
# cursor.execute(
#     "SELECT *FROM talabalr(name) VALUES (nizomidin)"
# )

# 2

# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True


# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS authors(
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)


# cursor.execute(""" 
#     CREATE TABLE IF NOT Y KEY,
#         name VARCHAR(100),
#         author_id INTEGER REFERENCES authors(id)
#     )
# """)

# cursor.execute("INSERT INTO authors(name) VALUES('nizom') RETURNING id")
# author_id = cursor.fetchone()[0]

# cursor.execute(f"INSERT INTO books(name, author_id) VALUES('Python kitob', {author_id})")
# cursor.execute("""
#     SELECT authors.name, books.name
#     FROM authors
#     LEFT JOIN books ON authors.id = books.author_id
# """)

# rows = cursor.fetchall()
# for row in rows:
#     print(row)






# 3

# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True

# DATABASE yaratish
# cursor.execute("CREATE DATABASE market")
# print('😀  yaratildi')


# cursor.execute(""" 
#     CREATE TABLE  market(
#         id SERIAL PRIMARY KEY,
#         brand VARCHAR(100),
#         model VARCHAR(100),
#         price NUMERIC(10,2)
#     )
# """)
# print('😀 yaratildi')


# cursor.execute(
#     "INSERT INTO market (brand, model, price) VALUES "
#     "('Artel', 'TV 90', 15000000), "ss
#     "('Artel', 'muzlatgich', 100000000), "
#     "('Samsung', 'S25 Ultra', 150000000), "
#     "('Samsung', 'TV 90', 200000000)"
# )
# print('😀 yaratildi')
# cursor.execute(
# # "SELECT * FROM market WHERE brand  IN ('Artel')"
# )
# rows = cursor.fetchall()
# for row in rows:
#     print(row)
# cursor.close()
# ulanish.close()


# 4


# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True

# # cursor.execute("CREATE DATABASE raestaron")
# # print('😀  yaratildi')


# cursor.execute(
#     """CREAT TABLE mijoz(
#     id SERIAL PRIMARY KEY
#     name VARCHAR(100)
#     buyurma VARCHAR(100)
#     )"""
# )
# print("ISHLDI 😀")




  


# 50710118300011



# 5


# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True
      
# cursor.execute("CREATE DATABASE scholl")
# print('  yaratildi')

# cursor.execute(""" 
#     CREATE TABLE  student(
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)
# print('😀 yaratildi')

# cursor.execute(""" 
#     CREATE TABLE  teachers(
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)
# print(' yaratildi')

# cursor.execute(" INSERT INTO teachers(name,subject) VALUES('Mirzobek','backent')")

# cursor.execute(
#     "SELECT * FROM student CROSS JOIN teachers"
# )
# rows =cursor.fetchall()
# for row in rows:
#     print("row")


 



# import psycopg2
# from db import db_connect

# conn = db_connect()
# conn.autocommit = True
# cursor = conn.cursor()


# cursor.execute("""
# CREATE TABLE customers(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
# )
# """)

# print("✅  jadval yaratildi")

# cursor.execute("""
# CREATE TABLE tables(
#     id SERIAL PRIMARY KEY,
#     table_number INT
# )
# """)

# print("✅ jadval yaratildi")

# cursor.execute("""
# CREATE TABLE menu(
#     id SERIAL PRIMARY KEY,
#     product VARCHAR(100),
#     price INT
# )
# """)
  
#   print("✅  jadval yaratildi")

# cursor.execute("""
# CREATE TABLE orders(
#     id SERIAL PRIMARY KEY,
#     customer_id INT,
#     table_id INT,
#     menu_id INT,
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
#     FOREIGN KEY (customer_id) REFERENCES customers(id),
#     FOREIGN KEY (table_id) REFERENCES tables(id),
#     FOREIGN KEY (menu_id) REFERENCES menu(id)
# )
# """)

# print("✅ Barcha jadval yaratildi")

# cursor.execute("""
# INSERT INTO menu(product, price)
# VALUES
# ('osh', 25000),
# ('shashlik', 30000),
# ('cola', 10000)
# """)

# print("✅ Menu qo‘shildi")

# cursor.execute("INSERT INTO customers(name) VALUES('Ali')")
# print("qoshildi")

# cursor.execute("INSERT INTO customers(name) VALUES('nizomidin')")
# print("qoshildi😊")

# cursor.execute("""
#     SELECT cistomer.name, menu.name
#     FROM customer
#     INNER JOIN menu_id  ON  customer_id
# """)

# rows = cursor.fetchall()
# for row in rows:
#     print(row)




import psycopg2
from db import db_connect

conn = db_connect()
conn.autocommit = True
cursor = conn.cursor()

# cursor.execute("CREATE DATABASE boqcha")
# print('  yaratildi')

# cursor.execute("""
# CREATE TABLE bolalar(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
# )
# """)
# print("YARATILDI")

# cursor.execute("INSERT INTO bolalar(name) VALUES('nizomjon')")
# print("qoishildi 😊")

# cursor.execute("""
# CREATE TABLE class(
#     id SERIAL PRIMARY KEY,
#     namber INT``
# )
# """)
# print("YARATILDI")

# cursor.execute("INSERT INTO class(namber) VALUES('5')")
# print("qoishildi 😊")

# cursor.execute("""
# CREATE TABLE navbat(
#     bolalar_id INT,
#     class_id INT
# )
# """)
# print("YARATILDI")

# cursor.execute("INSERT INTO navbat(bolalar_id, class_id) VALUES(1, 1)")
# print("yaratildi")
# 
# cursor.execute("""
#     SELECT bolalar.name, class.namber FROM navbat INNER  JOIN bolalar ON bolalar.id = navbat.bolalar_id INNER JOIN class ON class.id = navbat.class_id
# """)

# print("qoshildi")
# rows = cursor.fetchall()
# for bola in bolalar:
#     print(bola)




# import psycopg2
# from db import db_connect

# conn = db_connect()
# conn.autocommit = True
# cursor = conn.cursor()
# cursor.execute("CREATE DATABASE avto")

















