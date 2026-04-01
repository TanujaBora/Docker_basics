from flask import Flask
import pymysql

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Falsk"

@app.route('/insert_data')
def insert_data():
    #connect to database
    connection = pymysql.connect(
        host = 'mysql_container',
        user = 'root',
        password = 'demopassword',
        database ='demodb'
    )

    cursor = connection.cursor()

    #insert data
    insert_query = "insert into users(city, temprature) values(%s, %s)"

    data = ('New York', 25)
    cursor.execute(insert_query, data)

    #cmmit the transaction
    connection.commit()

    #close the connection
    cursor.close()
    connection.close()

    return "Data inserted successfully"

if __name__ == '__main__':
    app.run(host = '0.0.0.0', port = 5000, debug = True)