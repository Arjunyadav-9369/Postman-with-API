from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary in-memory database (List)
books = []

# ----------------------------
# HOME ROUTE (Optional)
# ----------------------------
@app.route('/')
def home():
    return "Library Book Management API is Running!"

# ----------------------------
# CREATE - Add a new book
# ----------------------------
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()

    # Validation
    if not data or "id" not in data or "title" not in data or "author" not in data or "price" not in data:
        return jsonify({"error": "Please provide id, title, author, price"}), 400

    # Check duplicate ID
    for book in books:
        if book["id"] == data["id"]:
            return jsonify({"error": "Book with this ID already exists"}), 400

    books.append(data)
    return jsonify({"message": "Book added successfully", "book": data}), 201


# ----------------------------
# READ - Get all books
# ----------------------------
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify({"total_books": len(books), "books": books}), 200


# ----------------------------
# READ - Get a single book by ID
# ----------------------------
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book), 200

    return jsonify({"error": "Book not found"}), 404


# ----------------------------
# UPDATE - Update book details by ID
# ----------------------------
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()

    for book in books:
        if book["id"] == book_id:
            # Update only the fields user gives
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            book["price"] = data.get("price", book["price"])

            return jsonify({"message": "Book updated successfully", "book": book}), 200

    return jsonify({"error": "Book not found"}), 404


# ----------------------------
# DELETE - Delete a book by ID
# ----------------------------
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books

    for book in books:
        if book["id"] == book_id:
            books = [b for b in books if b["id"] != book_id]
            return jsonify({"message": "Book deleted successfully"}), 200

    return jsonify({"error": "Book not found"}), 404


# ----------------------------
# Run Flask App
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)
