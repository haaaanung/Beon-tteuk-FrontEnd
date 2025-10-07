# backend/server.py
from flask_cors import CORS
import sys
sys.path.append("../../Beon-tteuk-AI")
from flask import Flask, request, jsonify
from geminiAPI import input_process  # 위에서 작성한 input_process 함수
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})
app.config["UPLOAD_FOLDER"] = "./uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    
@app.route("/api/process", methods=["POST","OPTIONS"])
def process_input():
    if request.method == "OPTIONS":
        # 브라우저 preflight 요청에 대한 응답
        return '', 200
    inputs = []

    # text 입력
    if "text" in request.form:
        inputs.append({"type": "text", "content": request.form["text"]})

    # 파일 입력 (다중 가능)
    for f in request.files.getlist("files"):
        filename = secure_filename(f.filename)
        f.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        f.seek(0)
        inputs.append({"type": "file", "file": f})

    # Gemini API 처리
    result = input_process(inputs)
    return jsonify({"result": result})

@app.route("/api/test")
def test():
    return "ok"

if __name__ == "__main__":
    app.run(port=5000, debug=True)

