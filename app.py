
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Temporary storage for books
books = []
next_book_id = 1


@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Library Book Tracker</title>
        <style>
            body {
                font-family: Arial;
                margin: 40px;
                background-color: #f5f5f5;
            }
            h1 { color: #333; }
            .book {
                background: white;
                padding: 15px;
                margin: 10px 0;
                border-radius: 8px;
            }
            button {
                padding: 7px 12px;
                cursor: pointer;
            }
            input {
                padding: 10px;
                margin: 5px;
            }
        </style>
    </head>
    <body>
        <h1>Library Book Tracker</h1>

        <h2>Add a Book</h2>

        <form action="/add" method="POST">
            <input type="text" name="title"
                   placeholder="Book Title" required>

            <input type="text" name="author"
                   placeholder="Author Name" required>

            <button type="submit">Add Book</button>
        </form>

        <h2>Book Collection</h2>

        {% for book in books %}
        <div class="book">
            <h3>{{ book.title }}</h3>
            <p>Author: {{ book.author }}</p>
            <p>Status: {{ book.status }}</p>

            {% if book.status == "Available" %}
            <form action="/issue/{{ book.id }}" method="POST">
                <button type="submit">Issue Book</button>
            </form>
            {% else %}
            <form action="/return/{{ book.id }}" method="POST">
                <button type="submit">Return Book</button>
            </form>
            {% endif %}
        </div>
        {% else %}
        <p>No books added yet.</p>
        {% endfor %}

    </body>
    </html>
    """, books=books)


@app.route("/add", methods=["POST"])
def add_book():
    global next_book_id

    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if title and author:
        books.append({
            "id": next_book_id,
            "title": title,
            "author": author,
            "status": "Available"
        })
        next_book_id += 1

    return redirect(url_for("home"))


@app.route("/issue/<int:book_id>", methods=["POST"])
def issue_book(book_id):
    for book in books:
        if book["id"] == book_id:
            book["status"] = "Issued"
            break

    return redirect(url_for("home"))


@app.route("/return/<int:book_id>", methods=["POST"])
def return_book(book_id):
    for book in books:
        if book["id"] == book_id:
            book["status"] = "Available"
            break

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
