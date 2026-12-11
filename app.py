from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

books = [
    {"id": 1, "title": "Война и мир", "author": "Лев Толстой"},
    {"id": 2, "title": "Преступление и наказание", "author": "Фёдор Достоевский"}
]

next_id = 3


@app.route('/')
def index():
    query = request.args.get('q', '').lower()
    filtered_books = books

    if query:
        filtered_books = [b for b in books if query in b['title'].lower()]

    return render_template('index.html', books=filtered_books, query=query)


@app.route('/add', methods=['GET', 'POST'])
def add_book():
    global next_id
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']

        new_book = {"id": next_id, "title": title, "author": author}
        books.append(new_book)
        next_id += 1

        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    book = next((b for b in books if b['id'] == book_id), None)

    if not book:
        return "Книга не найдена", 404

    if request.method == 'POST':
        book['title'] = request.form['title']
        book['author'] = request.form['author']
        return redirect(url_for('index'))

    return render_template('edit.html', book=book)


@app.route('/delete/<int:book_id>')
def delete_book(book_id):
    global books
    books = [b for b in books if b['id'] != book_id]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)