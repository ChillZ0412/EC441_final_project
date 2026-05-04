from flask import Flask, request

app = Flask(__name__)

LOGIN_PAGE = '''
<!DOCTYPE html>
<html>
<body>
  <h2>Secure Login (HTTPS)</h2>
  <form method="POST" action="/login">
    <input type="text" name="username" placeholder="Username"><br>
    <input type="password" name="password" placeholder="Password"><br>
    <button type="submit">Log in</button>
  </form>
</body>
</html>
'''

@app.route('/')
def home():
    return LOGIN_PAGE

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    print(f"[HTTPS] Credentials received: {username}:{password}")

    return f"<h3>Welcome, {username}! Your login was sent over HTTPS.</h3>"

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=443,
        ssl_context=('cert.pem', 'key.pem')
    )
