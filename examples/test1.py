from flask import Flask

app = Flask(
__name__
)

@app.route('/')
def hello():
    return '服务器1'

if __name__ == '__main__':
    app.run(
        port=5000
    )