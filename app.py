from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Datos simples para la primera lista
    items = ["Manzana", "Banana", "Naranja", "Uva"]
    
    # Datos más complejos para la segunda lista
    elementos = [
        {"nombre": "Python", "descripcion": "Lenguaje de programación"},
        {"nombre": "HTML", "descripcion": "Lenguaje de marcado"},
        {"nombre": "CSS", "descripcion": "Lenguaje de estilos"},
        {"nombre": "JavaScript", "descripcion": "Lenguaje de scripting"}
    ]
    
    return render_template('template.html', 
                         items=items, 
                         elementos=elementos)

if __name__ == '__main__':
    app.run(debug=True)