from flask import Flask, request, jsonify
from db import init_db, insert_date, get_connection
from flask import Flask, request, jsonify
import mysql.connector, os

app = Flask(__name__)

db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'root'),
    'database': os.getenv('DB_NAME', 'appdb')
}

@app.route('/save', methods=['GET', 'POST'])
def save_data():
    if request.method == 'GET':
        return "Use POST method to save data.", 200

    data = request.get_json()
    date_value = data.get('date')
    if not date_value:
        return jsonify({'error': 'Date is required'}), 400

    insert_date(date_value)
    return jsonify({'status': 'success', 'date': date_value})

@app.route('/list', methods=['GET'])
def list_dates():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM dates ORDER BY id DESC")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

