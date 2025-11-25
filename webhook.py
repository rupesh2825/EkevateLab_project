from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/alert', methods=['POST'])
def alert():
    data = request.json
    os.system("ansible-playbook selfheal.yml")
    return "OK"

app.run(host="0.0.0.0", port=5001)

