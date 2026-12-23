
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Temporary storage for books
books = []
next_book_id = 1


HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Library Book Tracker</title>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">

    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'DM Sans', sans-serif;
            background: #f7f8f6;
            color: #26352d;
        }

        .sidebar {
            width: 245px;
            height: 100vh;
            position: fixed;
            background: #183c30;
            color: white;
            padding: 32px 22px;
        }

        .brand {
            font-family: 'Playfair Display', serif;
            font-size: 23px;
            margin-bottom: 55px;
        }

        .brand span {
            color: #c6d9a8;
        }

        .nav-label {
            color: #a6b9ad;
            font-size: 11px;
            letter-spacing: 2px;
            margin-bottom: 15px;
        }

        .nav-item {
            background: #315444;
            padding: 14px;
            border-radius: 9px;
            font-size: 14px;
        }

        .sidebar-bottom {
            position: absolute;
            bottom: 30px;
            color: #bdcfc4;
            font-size: 12px;
            line-height: 1.8;
        }

        .main {
            margin-left: 245px;
            padding: 42px 55px;
            max-width: 1500px;
        }

        .topbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 40px;
            gap: 15px;
        }

        .eyebrow {
            color: #829186;
            font-size: 12px;
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 9px;
        }

        h1 {
            font-family: 'Playfair Display', serif;
            font-size: 34px;
            color: #203d30;
        }

        .date {
            color: #7b887f;
            font-size: 13px;
        }

        .welcome {
            background: #e7eee5;
            padding: 30px 34px;
            border-radius: 15px;
            margin-bottom: 30px;
        }

        .welcome h2 {
            font-family: 'Playfair Display', serif;
            font-size: 25px;
            margin-bottom: 9px;
        }

        .welcome p {
            color: #63776a;
            font-size: 14px;
            line-height: 1.7;
        }

        .stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 18px;
            margin-bottom: 40px;
        }

        .stat-card {
            background: white;
            border: 1px solid #e9eee9;
            border-radius: 13px;
            padding: 22px;
        }

        .stat-title {
            font-size: 13px;
            color: #78857c;
            margin-bottom: 13px;
        }

        .stat-number {
            font-size: 30px;
            font-weight: 700;
            color: #244b38;
        }

        .section-heading {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            gap: 15px;
        }

        h2 {
            font-family: 'Playfair Display', serif;
            font-size: 24px;
        }

        .collection-count {
            font-size: 12px;
            color: #7b887f;
            margin-top: 5px;
        }

        .search {
            padding: 12px 15px;
            border: 1px solid #dfe7df;
            background: white;
            border-radius: 8px;
            width: 220px;
            font-family: inherit;
            outline: none;
        }

        .search:focus, input:focus {
            border-color: #71977c;
        }

        .add-section {
            background: white;
            border: 1px solid #e9eee9;
            padding: 22px;
            border-radius: 13px;
            margin-bottom: 25px;
        }

        .add-section h3 {
            font-size: 15px;
            margin-bottom: 16px;
        }

        .add-form {
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
        }

        input {
            padding: 12px 14px;
            border: 1px solid #dfe7df;
            border-radius: 8px;
            font-family: inherit;
            flex: 1;
            min-width: 150px;
            outline: none;
        }

        button {
            border: none;
            cursor: pointer;
            border-radius: 8px;
            font-family: inherit;
            font-weight: 600;
            transition: 0.2s;
        }

        .add-btn {
            background: #244b38;
            color: white;
            padding: 12px 20px;
        }

        button:hover {
            opacity: 0.85;
            transform: translateY(-1px);
        }

        .book-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
            gap: 18px;
        }

        .book-card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            border: 1px solid #e9eee9;
            transition: 0.2s;
        }

        .book-card:hover {
            border-color: #b5cbb9;
            box-shadow: 0 7px 20px rgba(30, 65, 45, 0.06);
        }

        .book-icon {
            background: #edf2e9;
            width: 44px;
            height: 44px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            font-size: 22px;
            margin-bottom: 18px;
        }

        .book-card h3 {
            font-family: 'Playfair Display', serif;
            font-size: 19px;
            margin-bottom: 7px;
            overflow-wrap: anywhere;
        }

        .author {
            color: #89948b;
            font-size: 13px;
            margin-bottom: 18px;
        }

        .status {
            display: inline-block;
            font-size: 11px;
            font-weight: 700;
            padding: 6px 10px;
            border-radius: 20px;
            margin-bottom: 18px;
        }

        .available {
            background: #e5f3e8;
            color: #327044;
        }

        .issued {
            background: #fff0df;
            color: #a66a24;
        }

        .action-btn {
            width: 100%;
            padding: 10px;
            background: #edf2ee;
            color: #315642;
            font-size: 12px;
        }

        .empty {
            background: white;
            border: 1px dashed #cbd8cd;
            padding: 45px 20px;
            border-radius: 12px;
            text-align: center;
            color: #849087;
            grid-column: 1 / -1;
        }

        .empty strong {
            display: block;
            color: #34513e;
            margin-bottom: 8px;
        }

        .footer {
            text-align: center;
            color: #9aa49c;
            font-size: 12px;
            margin-top: 50px;
            padding-bottom: 20px;
        }

        @media (max-width: 850px) {
            .sidebar {
                display: none;
            }

            .main {
                margin-left: 0;
                padding: 28px 20px;
            }

            .stats {
                grid-template-columns: 1fr;
            }

            .topbar {
                align-items: flex-start;
                flex-direction: column;
            }

            .section-heading {
                align-items: flex-start;
                flex-direction: column;
            }

            .search {
                width: 100%;
            }
        }
    </style>
</head>

<body>

<aside class="sidebar">
    <div class="brand">Book<span>Haven.</span></div>

    <div class="nav-label">WORKSPACE</div>
    <div class="nav-item">▣ &nbsp; Library Overview</div>

    <div class="sidebar-bottom">
        <p>LIBRARY MANAGEMENT</p>
        <p>Organize. Discover. Read.</p>
    </div>
</aside>

<main class="main">

    <header class="topbar">
        <div>
            <div class="eyebrow">YOUR PERSONAL LIBRARY</div>
            <h1>Library Overview</h1>
        </div>
        <div class="date" id="today"></div>
    </header>

    <section class="welcome">
        <h2>A little space for big stories.</h2>
        <p>
            Keep your collection organized, manage borrowed books
            and make every reading experience count.
        </p>
    </section>

    <section class="stats">

        <div class="stat-card">
            <div class="stat-title">Total Books</div>
            <div class="stat-number">{{ books|length }}</div>
        </div>

        <div class="stat-card">
            <div class="stat-title">Available Books</div>
            <div class="stat-number">{{ available }}</div>
        </div>

        <div class="stat-card">
            <div class="stat-title">Currently Issued</div>
            <div class="stat-number">{{ issued }}</div>
        </div>

    </section>

    <section class="add-section">
        <h3>＋ &nbsp; Add a new book</h3>

        <form class="add-form" action="/add" method="POST">
            <input type="text" name="title"
                   placeholder="Enter book title" required>

            <input type="text" name="author"
                   placeholder="Enter author name" required>

            <button class="add-btn" type="submit">
                Add to Library
            </button>
        </form>
    </section>

    <section>

        <div class="section-heading">
            <div>
                <h2>Your Collection</h2>
                <p class="collection-count">
                    {{ books|length }} books in your library
                </p>
            </div>

            <input class="search" id="search"
                   type="text"
                   placeholder="Search books or authors...">
        </div>

        <div class="book-grid" id="bookGrid">

            {% for book in books %}

            <div class="book-card"
                 data-search="{{ book.title|lower }} {{ book.author|lower }}">

                <div class="book-icon">📖</div>

                <h3>{{ book.title }}</h3>
                <p class="author">By {{ book.author }}</p>

                {% if book.status == "Available" %}
                    <span class="status available">● Available</span>

                    <form action="/issue/{{ book.id }}" method="POST">
                        <button class="action-btn" type="submit">
                            Issue Book →
                        </button>
                    </form>
                {% else %}
                    <span class="status issued">● Issued</span>

                    <form action="/return/{{ book.id }}" method="POST">
                        <button class="action-btn" type="submit">
                            Return Book →
                        </button>
                    </form>
                {% endif %}

            </div>

            {% else %}

            <div class="empty">
                <strong>Your library is waiting for its first story.</strong>
                Add a book using the form above to get started.
            </div>

            {% endfor %}

        </div>

        <p id="noResults" class="empty" style="display:none; margin-top:15px;">
            No matching books found.
        </p>

    </section>

    <footer class="footer">
        BookHaven · Your personal library management space
    </footer>

</main>

<script>
    document.getElementById("today").textContent =
        new Date().toLocaleDateString("en-IN", {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        });

    const search = document.getElementById("search");
    const cards = document.querySelectorAll(".book-card");
    const noResults = document.getElementById("noResults");

    search.addEventListener("input", function () {
        const query = this.value.toLowerCase().trim();
        let visible = 0;

        cards.forEach(card => {
            const match = card.dataset.search.includes(query);
            card.style.display = match ? "" : "none";

            if (match) visible++;
        });

        noResults.style.display =
            cards.length > 0 && visible === 0 ? "block" : "none";
    });
</script>

</body>
</html>
"""


@app.route("/")
def home():
    available = sum(1 for book in books if book["status"] == "Available")
    issued = sum(1 for book in books if book["status"] == "Issued")

    return render_template_string(
        HTML,
        books=books,
        available=available,
        issued=issued
    )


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
