from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/update')
def update():
    # Di sini kamu bisa jalankan logika seperti:
    # Ambil data dari Google Sheets, proses, simpan ke database, dll
    return jsonify({'status': 'success', 'message': 'Data updated'})

if __name__ == '__main__':
    app.run()