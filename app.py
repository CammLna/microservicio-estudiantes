from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "online",
        "service": "Microservicio DevOps",
        "version": "1.1.0"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/api/v1/info", methods=["GET"])
def info():
    return jsonify({
        "proyecto": "Evaluacion Parcial 3 DevOps",
        "integrantes": ["Camila Luna", "Cristobal Sotelo", "Gerardo Bustos"],
        "estado": "observabilidad y cumplimiento"
    }), 200


@app.route("/api/v1/simular-error", methods=["GET"])
def simular_error():
    fallar = request.args.get("fallar", "false").lower() == "true"
    if fallar:
        app.logger.error("Falla simulada activada en /api/v1/simular-error")
        return jsonify({"status": "error", "detalle": "Falla critica simulada para pruebas"}), 500
    return jsonify({"status": "ok", "detalle": "Sin fallas simuladas"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
def prueba_insegura():
    return eval('1 + 1')


import subprocess
def falla_critica():
    subprocess.Popen('ls', shell=True)


import os, subprocess
def falla_alta():
    cmd = os.getenv('CMD', 'ls')
    subprocess.Popen(cmd, shell=True)

