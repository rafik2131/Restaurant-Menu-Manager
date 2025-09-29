# Restaurant Menu Manager with Flask

A simple web application for managing restaurant menu items using Flask and PostgreSQL.

## Features

- **View Menu**: Display all menu items in both card and table format
- **Add Items**: Add new menu items with name and price
- **Update Items**: Edit existing menu items
- **Delete Items**: Remove items from the menu
- **Responsive Design**: Works on desktop and mobile devices
- **Modern UI**: Clean, Bootstrap-based interface

## Prerequisites

- Python 3.7+
- PostgreSQL database
- Existing `menu_items` table with columns: `id`, `name`, `price`

## Installation

1. **Clone or download the project**
   ```bash
   cd "Restaurant Menu Manager with Flask"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` file with your database credentials:
   ```
   DB_HOST=localhost
   DB_NAME=restaurant_db
   DB_USER=postgres
   DB_PASSWORD=your_password_here
   DB_PORT=5432
   SECRET_KEY=your-secret-key-here
   ```

4. **Ensure your PostgreSQL database is running**
   - Make sure PostgreSQL is installed and running
   - Verify your database exists
   - Ensure the `menu_items` table exists with the correct schema

## Database Schema

The application expects a `menu_items` table with the following structure:

```sql
CREATE TABLE menu_items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL
);
```

## Usage

1. **Start the Flask application**
   ```bash
   python app.py
   ```

2. **Open your web browser**
   Navigate to `http://localhost:5000`

3. **Use the application**
   - View all menu items on the main page
   - Click "Add New Item" to add items
   - Click "Edit" to modify existing items
   - Click "Delete" to remove items (with confirmation)

## Routes

- `/` - Redirects to menu page
- `/menu` - Display all menu items
- `/add` - Form to add new menu item
- `/update/<item_id>` - Form to update existing item
- `/delete/<item_id>` - Delete item by ID

## Features

### User Interface
- **Responsive Design**: Works on all device sizes
- **Card Layout**: Beautiful card-based display for menu items
- **Table View**: Detailed table view for larger screens
- **Bootstrap Styling**: Modern, professional appearance
- **Font Awesome Icons**: Intuitive iconography

### Functionality
- **Form Validation**: Client and server-side validation
- **Error Handling**: Comprehensive error messages
- **Flash Messages**: User feedback for all operations
- **Confirmation Dialogs**: Safe deletion with confirmation
- **Price Formatting**: Proper currency display

### Security
- **Input Validation**: Prevents invalid data entry
- **SQL Injection Protection**: Uses parameterized queries
- **CSRF Protection**: Flask's built-in CSRF protection

## Development

The application is built with:
- **Flask**: Web framework
- **psycopg2**: PostgreSQL adapter
- **Bootstrap 5**: CSS framework
- **Font Awesome**: Icons
- **python-dotenv**: Environment variable management

## Troubleshooting

### Database Connection Issues
- Verify PostgreSQL is running
- Check database credentials in `.env` file
- Ensure the database and table exist
- Check firewall settings if using remote database

### Common Errors
- **"Database connection failed"**: Check your database configuration
- **"Item not found"**: The item ID doesn't exist in the database
- **"Price must be a valid number"**: Enter a numeric value for price

## License

This project is open source and available under the MIT License.

