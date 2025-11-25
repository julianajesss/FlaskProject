from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return '<h1>Hello World :)</h1>'

@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"

if __name__ == '__main__':
    app.run()

def covert_fahrenheit_to_celsius(celsius):
    fahrenheit = celsius * 9.0 / 5 + 32
    return fahrenheit

@app.route('/f')
@app.route('/f/<celsius>')
def f(celsius=""):
    celsius = float(celsius)
    return f'{celsius} degrees celsius in fahrenheit is {covert_fahrenheit_to_celsius(celsius)}'
