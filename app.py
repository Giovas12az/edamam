from flask import Flask, render_template, request
import requests

API_KEY = "sLOQcyN5wjjcoLFfb9y7p7Drc5Yp6kotwn8yF9XR"

app = Flask(__name__)
@app.route('/') 
def index(): 
    return render_template('index.html')

@app.route('/buscar', methods=['GET'])
def buscar():
    query = request.args.get('query', '').strip()

    if not query:
        return render_template('resultados.html', alimentos=[], mensaje="Por favor, escribe un alimento.")

    url = "https://api.nal.usda.gov/fdc/v1/foods/search"
    params = {
        "query": query,
        "api_key": API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "foods" in data and len(data["foods"]) > 0:
        alimentos = data["foods"]
        return render_template('resultados.html', alimentos=alimentos, mensaje=None)
    else:
        return render_template('resultados.html', alimentos=[], mensaje="No se encontraron alimentos para ese término.")

if __name__ == '__main__': 
    app.run(debug=True)