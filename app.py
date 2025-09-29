from flask import Flask, render_template, request, redirect, url_for, flash
import psycopg2
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key-here')

# Database configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'database': os.environ.get('DB_NAME', 'restaurant_db'),
    'user': os.environ.get('DB_USER', 'postgres'),
    'password': os.environ.get('DB_PASSWORD', 'password'),
    'port': os.environ.get('DB_PORT', '5432')
}

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        return None

@app.route('/')
def index():
    """Redirect to menu page"""
    return redirect(url_for('menu'))

@app.route('/menu')
def menu():
    """Display all menu items"""
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed', 'error')
        return render_template('menu.html', items=[])
    
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, price FROM menu_items ORDER BY id;')
        items = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('menu.html', items=items)
    except psycopg2.Error as e:
        flash(f'Error fetching menu items: {e}', 'error')
        return render_template('menu.html', items=[])

@app.route('/add', methods=['GET', 'POST'])
def add_item():
    """Add a new menu item"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        price = request.form.get('price', '').strip()
        
        if not name or not price:
            flash('Name and price are required', 'error')
            return render_template('add_item.html')
        
        try:
            price_float = float(price)
            if price_float < 0:
                flash('Price must be a positive number', 'error')
                return render_template('add_item.html')
        except ValueError:
            flash('Price must be a valid number', 'error')
            return render_template('add_item.html')
        
        conn = get_db_connection()
        if not conn:
            flash('Database connection failed', 'error')
            return render_template('add_item.html')
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO menu_items (name, price) VALUES (%s, %s);',
                (name, price_float)
            )
            conn.commit()
            cursor.close()
            conn.close()
            flash(f'Item "{name}" added successfully!', 'success')
            return redirect(url_for('menu'))
        except psycopg2.Error as e:
            flash(f'Error adding item: {e}', 'error')
            return render_template('add_item.html')
    
    return render_template('add_item.html')

@app.route('/delete/<int:item_id>')
def delete_item(item_id):
    """Delete a menu item by ID"""
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed', 'error')
        return redirect(url_for('menu'))
    
    try:
        cursor = conn.cursor()
        # First check if item exists
        cursor.execute('SELECT name FROM menu_items WHERE id = %s;', (item_id,))
        item = cursor.fetchone()
        
        if not item:
            flash('Item not found', 'error')
            cursor.close()
            conn.close()
            return redirect(url_for('menu'))
        
        # Delete the item
        cursor.execute('DELETE FROM menu_items WHERE id = %s;', (item_id,))
        conn.commit()
        cursor.close()
        conn.close()
        flash(f'Item "{item[0]}" deleted successfully!', 'success')
    except psycopg2.Error as e:
        flash(f'Error deleting item: {e}', 'error')
    
    return redirect(url_for('menu'))

@app.route('/view/<int:item_id>')
def view_item(item_id):
    """View a specific menu item"""
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed', 'error')
        return redirect(url_for('menu'))
    
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, price, created_at FROM menu_items WHERE id = %s;', (item_id,))
        item = cursor.fetchone()
        
        if not item:
            flash('Item not found', 'error')
            cursor.close()
            conn.close()
            return redirect(url_for('menu'))
        
        cursor.close()
        conn.close()
        return render_template('view_item.html', item=item)
        
    except psycopg2.Error as e:
        flash(f'Error fetching item: {e}', 'error')
        return redirect(url_for('menu'))

@app.route('/update/<int:item_id>', methods=['GET', 'POST'])
def update_item(item_id):
    """Update a menu item"""
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed', 'error')
        return redirect(url_for('menu'))
    
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, price FROM menu_items WHERE id = %s;', (item_id,))
        item = cursor.fetchone()
        
        if not item:
            flash('Item not found', 'error')
            cursor.close()
            conn.close()
            return redirect(url_for('menu'))
        
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            price = request.form.get('price', '').strip()
            
            if not name or not price:
                flash('Name and price are required', 'error')
                cursor.close()
                conn.close()
                return render_template('update_item.html', item=item)
            
            try:
                price_float = float(price)
                if price_float < 0:
                    flash('Price must be a positive number', 'error')
                    cursor.close()
                    conn.close()
                    return render_template('update_item.html', item=item)
            except ValueError:
                flash('Price must be a valid number', 'error')
                cursor.close()
                conn.close()
                return render_template('update_item.html', item=item)
            
            # Update the item
            cursor.execute(
                'UPDATE menu_items SET name = %s, price = %s WHERE id = %s;',
                (name, price_float, item_id)
            )
            conn.commit()
            cursor.close()
            conn.close()
            flash(f'Item updated successfully!', 'success')
            return redirect(url_for('menu'))
        
        cursor.close()
        conn.close()
        return render_template('update_item.html', item=item)
        
    except psycopg2.Error as e:
        flash(f'Error updating item: {e}', 'error')
        return redirect(url_for('menu'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

