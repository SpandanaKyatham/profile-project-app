from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <form method="POST" action="/submit">

        <h2>User Profile Form</h2>

        Name:
        <input type="text" name="name">

        <br><br>

        Bio:
        <input type="text" name="bio">

        <br><br>

        Image URL:
        <input type="text" name="image">

        <br><br>

        <button type="submit">
            Submit
        </button>

    </form>
    '''

@app.route('/submit', methods=['POST'])
def submit():

    name = request.form['name']
    bio = request.form['bio']
    image = request.form['image']

    return f'''
    <div style="text-align:center">

        <h1>User Profile Card</h1>

        <img src="{image}" width="150">

        <h2>{name}</h2>

        <p>{bio}</p>

    </div>
    '''

app.run(debug=True)