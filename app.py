from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ----------------------------
# DATABASE INITIALIZATION
# ----------------------------
def init_db():
    conn = sqlite3.connect('recipes.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            ingredients TEXT NOT NULL,
            instructions TEXT NOT NULL,
            status TEXT DEFAULT 'Pending'
        )
    ''')
    conn.commit()
    conn.close()

init_db()


# ----------------------------
# HOME PAGE
# ----------------------------
@app.route('/')
def index():
    conn = sqlite3.connect('recipes.db')
    c = conn.cursor()
    c.execute("SELECT * FROM recipes")
    recipes = c.fetchall()
    conn.close()
    return render_template('index.html', recipes=recipes)


# ----------------------------
# ADD RECIPE
# ----------------------------
@app.route('/add', methods=['GET', 'POST'])
def add_recipe():
    if request.method == 'POST':
        title = request.form['title']
        ingredients = request.form['ingredients']
        instructions = request.form['instructions']

        conn = sqlite3.connect('recipes.db')
        c = conn.cursor()
        c.execute(
            "INSERT INTO recipes (title, ingredients, instructions) VALUES (?, ?, ?)",
            (title, ingredients, instructions)
        )
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_recipe.html')


# ----------------------------
# MARK RECIPE AS COMPLETED
# ----------------------------
@app.route('/complete/<int:id>')
def mark_complete(id):
    conn = sqlite3.connect('recipes.db')
    c = conn.cursor()
    c.execute("UPDATE recipes SET status = 'Completed' WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')


# ----------------------------
# DELETE RECIPE (BONUS FEATURE)
# ----------------------------
@app.route('/delete/<int:id>')
def delete_recipe(id):
    conn = sqlite3.connect('recipes.db')
    c = conn.cursor()
    c.execute("DELETE FROM recipes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')


# ----------------------------
# RUN APPLICATION
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)