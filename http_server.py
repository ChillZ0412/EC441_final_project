from flask import Flask, request, render_template_string

app = Flask(__name__)

LOGIN_PAGE = '''
<!DOCTYPE html>
<html>
<body>
  <h2>Secure Login</h2>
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
    print(f"[!] Credentials received: {username}:{password}")
    return f"<h3>Welcome, {username}!</h3>"

if __name__ == '__main__':
    # For HTTP, run on port 80
    app.run(host='0.0.0.0', port=80)
