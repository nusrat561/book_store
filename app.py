from flask import Flask, render_template, request

app = Flask(__name__)

# Sample data: books
books = [
    {"id": 1, "title": "Python Basics", "author": "John Doe", "price": 500},
    {"id": 2, "title": "Learning Flask", "author": "Jane Smith", "price": 600},
]

# Home page: list all books
@app.route('/')
def home():
    book_list = ""
    for book in books:
        book_list += f"{book['id']}. {book['title']} by {book['author']} - Rs.{book['price']}<br>"
    return f"<h1>Welcome to My Book Store</h1>{book_list}"

# Add a new book (via URL query for simplicity)
@app.route('/add')
def add_book():
    title = request.args.get('title')
    author = request.args.get('author')
    price = request.args.get('price')
    if title and author and price:
        new_id = len(books) + 1
        books.append({"id": new_id, "title": title, "author": author, "price": int(price)})
        return f"Book '{title}' added successfully! <a href='/'>Go Back</a>"
    return "Please provide title, author and price in URL parameters."

# Run the app on port 5028
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5028, debug=True)