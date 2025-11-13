from flask import Flask, render_template, request
import requests

app = Flask(__name__)

APP_ID = "2d7ea2b4"
APP_KEY = "b0def98734d2e58c65ae33cc6804955c"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/buscar', methods=['GET'])
def buscar():
    query = request.args.get('query', '').strip()

    if not query:
        return render_template('resultados.html', recetas=[], mensaje="Por favor, escribe un ingrediente.")

    url = (
        f"https://api.edamam.com/api/recipes/v2"
        f"?type=public&q={query}&app_id={APP_ID}&app_key={APP_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    if "hits" in data and len(data["hits"]) > 0:
        recetas = data["hits"]
        return render_template('resultados.html', recetas=recetas, mensaje=None)
    else:
        return render_template('resultados.html', recetas=[], mensaje="No se encontraron recetas para ese ingrediente.")

if __name__ == '__main__':
    app.run(debug=True)
