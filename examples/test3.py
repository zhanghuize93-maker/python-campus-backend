from flask import Flask

app = Flask(
__name__
)

@app.route('/')
def hello():
    return '服务器3'

if __name__ == '__main__':
    app.run(
        port=5002
    )