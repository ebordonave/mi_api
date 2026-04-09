from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def inicio():
    return "API en la nube funcionando 🚀"

@app.route('/saludo')
def saludo():
    return jsonify({"mensaje": "Hola te saludo desde  la nube el profe bordonave"})

if __name__ == '__main__':
    app.run()
