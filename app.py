from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/calculocompras', methods=['GET', 'POST'])
def calculoCompras():
    if request.method == 'POST':
        descuento = ''
        nombre = str(request.form['nombre'])
        edad = int(request.form['edad'])
        valorTarro = 9000
        cantTarros = int(request.form['cantTarros'])
        total = valorTarro * cantTarros

        if edad > 30:
            descuento = 0.25
        elif edad >= 18 and edad <= 30:
            descuento = 0.15
        else:
            descuento = 0

        total_descuento = total * descuento
        valor_final = total - total_descuento

        return render_template('calculocompras.html', nombre=nombre, edad=edad, valorTarro=valorTarro, cantTarros=cantTarros, descuento=descuento, total=total,
                               total_descuento=total_descuento, valor_final=valor_final)
    return  render_template('calculocompras.html')

@app.route('/iniciosesion', methods=['GET', 'POST'])
def inicioSesion():
    if request.method =='POST':
        usuarios = { "juan" : "admin", "pepe" : "user"}
        mensaje = ''
        nombre = str(request.form['nombre'])
        clave = str(request.form['clave'])

        if nombre in usuarios and usuarios[nombre] == clave:
            if nombre == "juan":
                mensaje = f"Bienvenido administrador {nombre}"
            elif nombre == "pepe":
                mensaje = f"Bienvenido usuario {nombre}"
        else:
            mensaje = "Usuario o contraseña incorrectos"
        return render_template('iniciosesion.html', mensaje=mensaje)
    return render_template('iniciosesion.html')

if __name__ == '__main__':
    app.run(debug=True)