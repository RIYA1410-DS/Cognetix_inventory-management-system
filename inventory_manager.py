import mysql.connector
from dotenv import load_dotenv
import os
load_dotenv()



# ---------------- DATABASE CONNECTION ----------------

try:
    connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
   

    if connection.is_connected():
        print("Successfully connected to MySQL!")

except mysql.connector.Error as error:
    print("Database connection failed:", error)
    exit()


# ---------------- VIEW PRODUCTS ----------------

def view_products():
    cursor = connection.cursor()

    cursor.execute(
        "SELECT product_id, product_name, category, quantity, price FROM products"
    )

    products = cursor.fetchall()

    print("\n--- INVENTORY ---")

    if not products:
        print("No products found.")
    else:
        for product in products:
            print(
                f"ID: {product[0]} | "
                f"Name: {product[1]} | "
                f"Category: {product[2]} | "
                f"Quantity: {product[3]} | "
                f"Price: {product[4]}"
            )

    cursor.close()


# ---------------- ADD PRODUCT ----------------

def add_product():
    try:
        name = input("Enter product name: ").strip()
        category = input("Enter category: ").strip()

        if not name or not category:
            print("Product name and category cannot be empty.")
            return

        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

        if price < 0:
            print("Price cannot be negative.")
            return

        cursor = connection.cursor()

        query = """
        INSERT INTO products (product_name, category, quantity, price)
        VALUES (%s, %s, %s, %s)
        """

        values = (name, category, quantity, price)

        cursor.execute(query, values)
        connection.commit()

        print("Product added successfully!")

        cursor.close()

    except ValueError:
        print("Invalid input. Quantity and price must be numbers.")

    except mysql.connector.Error as error:
        print("Database error:", error)


# ---------------- UPDATE PRODUCT ----------------

def update_product():
    try:
        product_id = int(input("Enter product ID to update: "))
        quantity = int(input("Enter new quantity: "))
        price = float(input("Enter new price: "))

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

        if price < 0:
            print("Price cannot be negative.")
            return

        cursor = connection.cursor()

        query = """
        UPDATE products
        SET quantity = %s, price = %s
        WHERE product_id = %s
        """

        values = (quantity, price, product_id)

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount == 0:
            print("Product ID not found.")
        else:
            print("Product updated successfully!")

        cursor.close()

    except ValueError:
        print("Invalid input. Please enter numbers for ID, quantity, and price.")

    except mysql.connector.Error as error:
        print("Database error:", error)


# ---------------- DELETE PRODUCT ----------------

def delete_product():
    try:
        product_id = int(input("Enter product ID to delete: "))

        cursor = connection.cursor()

        query = "DELETE FROM products WHERE product_id = %s"

        cursor.execute(query, (product_id,))
        connection.commit()

        if cursor.rowcount == 0:
            print("Product ID not found.")
        else:
            print("Product deleted successfully!")

        cursor.close()

    except ValueError:
        print("Invalid input. Please enter a valid product ID.")

    except mysql.connector.Error as error:
        print("Database error:", error)


# ---------------- LOW STOCK REPORT ----------------

def low_stock_report():
    try:
        threshold = int(input("Enter low-stock threshold: "))

        if threshold < 0:
            print("Threshold cannot be negative.")
            return

        cursor = connection.cursor()

        query = """
        SELECT product_id, product_name, category, quantity, price
        FROM products
        WHERE quantity < %s
        """

        cursor.execute(query, (threshold,))

        products = cursor.fetchall()

        print("\n--- LOW STOCK REPORT ---")

        if not products:
            print("No products are below the stock threshold.")
        else:
            for product in products:
                print(
                    f"ID: {product[0]} | "
                    f"Name: {product[1]} | "
                    f"Category: {product[2]} | "
                    f"Quantity: {product[3]} | "
                    f"Price: {product[4]}"
                )

        cursor.close()

    except ValueError:
        print("Invalid input. Threshold must be a number.")

    except mysql.connector.Error as error:
        print("Database error:", error)


# ---------------- PRODUCT COUNT REPORT ----------------

def product_count_report():
    cursor = connection.cursor()

    query = """
    SELECT category, COUNT(*) AS product_count
    FROM products
    GROUP BY category
    ORDER BY category
    """

    cursor.execute(query)

    results = cursor.fetchall()

    print("\n--- PRODUCT COUNT REPORT ---")

    if not results:
        print("No products found.")
    else:
        for category, count in results:
            print(f"{category}: {count} product(s)")

    cursor.close()


# ---------------- BULK UPDATE ----------------

def bulk_update():
    try:
        category = input("Enter category to update: ").strip()
        amount = int(input("Enter quantity to add: "))

        if not category:
            print("Category cannot be empty.")
            return

        if amount <= 0:
            print("Quantity to add must be greater than zero.")
            return

        cursor = connection.cursor()

        query = """
        UPDATE products
        SET quantity = quantity + %s
        WHERE category = %s
        """

        cursor.execute(query, (amount, category))
        connection.commit()

        if cursor.rowcount == 0:
            print("No products found in this category.")
        else:
            print(
                f"Bulk update successful! "
                f"{cursor.rowcount} product(s) updated."
            )

        cursor.close()

    except ValueError:
        print("Invalid input. Quantity must be a number.")

    except mysql.connector.Error as error:
        print("Database error:", error)


# ---------------- MAIN MENU ----------------

def main():

    while True:

        print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
        print("1. View Products")
        print("2. Add Product")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Low Stock Report")
        print("6. Product Count Report")
        print("7. Bulk Update")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_products()

        elif choice == "2":
            add_product()

        elif choice == "3":
            update_product()

        elif choice == "4":
            delete_product()

        elif choice == "5":
            low_stock_report()

        elif choice == "6":
            product_count_report()

        elif choice == "7":
            bulk_update()

        elif choice == "8":
            print("Thank you for using the Inventory Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


# ---------------- PROGRAM START ----------------

main()


# ---------------- CLOSE DATABASE ----------------

connection.close()