from plistlib import loads

from flask import Flask, request

app = Flask(__name__)
@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/greeting')
def handle_greeting():
    # 호출할때 querystring 으로 target을 넘길건데 그값 print
    if target := request.args.get(key='target', default=''):
        print(target)

    return {"success": True, "message" : "Hello World!"}

@app.route('/user/<name>')
def handle_user_name(name):
    print(name, type(name))
    return {"success": False }

@app.route('/message', methods=['POST'])
def handle_message_post():
    print(request.data, type(request.data))
    r = loads(request.data)
    print(r['talker'], r['content'])
    return {"success": True }

@app.route('/simulate', methods=['POST'])
def handle_simulate_post():
    req = request.get_json()
    print(req, type(req))
    print(req['count'], req['objective'])
    return {"success": True ,"echo" : req }


if __name__ == '__main__':
    app.run(host="0.0.0.0")