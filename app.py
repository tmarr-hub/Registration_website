from flask import Flask

app = Flask(__Registration_website__)

@app.route('/')
def home():
    return "Welcome to my website!"

if __Registration_website__ == '__main__':
    app.run(debug=True)
