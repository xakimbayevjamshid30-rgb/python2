import psycopg2
def db_connect():
    ulash = psycopg2.connect(
        host="localhost", 
        database="boqcha",
        user="postgres",
        password="881401288jamshid"   
    )
    return ulash
