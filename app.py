from flask import Flask, render_template, request, redirect, session, url_for
from flask_bcrypt import Bcrypt
from db import users_collection, tasks_collection
from bson.objectid import ObjectId
from models.user import create_user_dict
from models.task import create_task_dict

app = Flask(__name__)
app.secret_key = 'your_secret_key'
bcrypt = Bcrypt(app)

@app.route('/')
def index():
    return redirect('/login')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = bcrypt.generate_password_hash(request.form['password']).decode('utf-8')
        user = create_user_dict(username, password)
        users_collection.insert_one(user)
        return redirect('/login')
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = users_collection.find_one({'email': request.form['username']})
        if user and bcrypt.check_password_hash(user['password'], request.form['password']):
            session['username'] = user['email']
            return redirect('/dashboard')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect('/login')
    tasks = tasks_collection.find({'username': session['username']})
    return render_template('dashboard.html', tasks=tasks)

@app.route('/add_task', methods=['POST'])
def add_task():
    if 'username' in session:
        title = request.form['title']
        desc = request.form['desc']
        due_date = request.form['due_date']
        location = request.form.get('location')
        task = create_task_dict(session['username'], title, desc, due_date, location)
        tasks_collection.insert_one(task)
    return redirect('/dashboard')

@app.route('/complete/<task_id>', methods=['POST'])
def complete_task(task_id):
    if 'username' in session:
        tasks_collection.update_one(
            {'_id': ObjectId(task_id), 'username': session['username']},
            {'$set': {'completed': True}}
        )
    return redirect('/dashboard')

@app.route('/delete_task/<task_id>', methods=['POST'])
def delete_task(task_id):
    if 'username' not in session:
        return redirect('/login')

    tasks_collection.delete_one({'_id': ObjectId(task_id), 'username': session['username']})
    return redirect('/dashboard')

@app.route('/edit_task/<task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    if 'username' not in session:
        return redirect('/login')

    task = tasks_collection.find_one({'_id': ObjectId(task_id), 'username': session['username']})
    if not task:
        return "Task not found or not authorized", 404

    if request.method == 'POST':
        updated_title = request.form['title']
        updated_desc = request.form['desc']
        updated_due_date = request.form['due_date']
        tasks_collection.update_one(
            {'_id': ObjectId(task_id)},
            {'$set': {
                'title': updated_title,
                'description': updated_desc,
                'due_date': updated_due_date
            }}
        )
        return redirect('/dashboard')

    return render_template('edit_task.html', task=task)

if __name__ == '__main__':
    app.run(debug=True)
