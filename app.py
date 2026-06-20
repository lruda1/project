from flask import Flask, render_template, request, jsonify
import sqlite3
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# DB
def init_db():
    conn = sqlite3.connect('books.db')
    c = conn.cursor()

    c.execute('''
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        description TEXT,
        image TEXT,
        category TEXT,
        year INTEGER
    )
    ''')

    conn.commit()
    conn.close()

init_db()

# home
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add')
def add_page():
    return render_template('add_book.html')

# API get books
@app.route('/api/books')
def get_books():
    category = request.args.get('category')

    conn = sqlite3.connect('books.db')
    c = conn.cursor()

    if category and category != "all":
        c.execute('SELECT * FROM books WHERE category = ?', (category,))
    else:
        c.execute('SELECT * FROM books')

    books = c.fetchall()
    conn.close()

    return jsonify([
        {
            "id": b[0],
            "title": b[1],
            "author": b[2],
            "description": b[3],
            "image": b[4],
            "category": b[5],
            "year": b[6]
        }
        for b in books
    ])

# add book
@app.route('/api/books', methods=['POST'])
def add_book():
    title = request.form['title']
    author = request.form['author']
    description = request.form['description']
    category = request.form.get('category')
    year = request.form.get('year')

    file = request.files.get('image')
    filename = ''

    if file:
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    conn = sqlite3.connect('books.db')
    c = conn.cursor()

    c.execute('''
        INSERT INTO books (title, author, description, image, category, year)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (title, author, description, filename, category, year))

    conn.commit()
    conn.close()

    return jsonify({"message": "Book added"})

# delete
@app.route('/api/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    c.execute('DELETE FROM books WHERE id=?', (id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Deleted"})

@app.route('/edit/<int:id>')
def edit_page(id):

    conn = sqlite3.connect('books.db')
    c = conn.cursor()

    c.execute(
        'SELECT * FROM books WHERE id=?',
        (id,)
    )

    book = c.fetchone()

    conn.close()

    return render_template(
        'edit_book.html',
        book=book
    )

@app.route('/api/books/<int:id>', methods=['PUT'])
def update_book(id):

    data = request.json

    conn = sqlite3.connect('books.db')
    c = conn.cursor()

    c.execute(
        '''
        UPDATE books
        SET
            title=?,
            author=?,
            description=?,
            category=?,
            year=?
        WHERE id=?
        ''',
        (
            data['title'],
            data['author'],
            data['description'],
            data['category'],
            data['year'],
            id
        )
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Updated"})

@app.route('/api/books/search')
def search_books():
    q = request.args.get('q', '')

    conn = sqlite3.connect('books.db')
    c = conn.cursor()

    c.execute("""
        SELECT * FROM books
        WHERE title LIKE ? OR author LIKE ?
    """, (f'%{q}%', f'%{q}%'))

    books = c.fetchall()
    conn.close()

    return jsonify([
        {
            "id": b[0],
            "title": b[1],
            "author": b[2],
            "description": b[3],
            "image": b[4],
            "category": b[5],
            "year": b[6]
        }
        for b in books
    ])

# book page
@app.route('/book/<int:id>')
def book(id):
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    c.execute('SELECT * FROM books WHERE id=?', (id,))
    book = c.fetchone()
    conn.close()

    return render_template('book.html', book=book)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
