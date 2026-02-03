from flask import Flask, render_template
from flask_socketio import SocketIO, send

# Instanciar Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = '123456'
socketio = SocketIO(app)

@app.route('/')
def index():
    return render_template('index.html')

# Gestionar eventos
@socketio.on('message')
def handle_message(msg):
    print(f"[RECIBIDO] {msg}")
    send(msg, broadcast=True)  # Enviar a todos los clientes

if __name__ == "__main__":
    socketio.run(app, debug=True)