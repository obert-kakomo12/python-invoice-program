"""
School Assignment: Python Invoicing Program
Description: A console-based program to record sales and generate formatted invoices.
"""

def get_product_database():
    """
    Returns a dictionary containing the product database.
    Each product has a code, name, unit type, and unit price.
    """
    return {
        "P001": {"name": "Laptop", "unit": "pcs", "price": 1200.00},
        "P002": {"name": "Wireless Mouse", "unit": "pcs", "price": 25.50},
        "P003": {"name": "Mechanical Keyboard", "unit": "pcs", "price": 85.00},
        "P004": {"name": "24-inch Monitor", "unit": "pcs", "price": 199.99},
        "P005": {"name": "USB-C Hub", "unit": "pcs", "price": 45.00},
        "P006": {"name": "1TB External SSD", "unit": "pcs", "price": 120.00},
        "P007": {"name": "Webcam HD", "unit": "pcs", "price": 55.00},
        "P008": {"name": "Noise Cancelling Mic", "unit": "pcs", "price": 75.00},
        "P009": {"name": "Laptop Stand", "unit": "pcs", "price": 30.00},
        "P010": {"name": "Desk Mat", "unit": "pcs", "price": 15.00}
    }

def print_invoice(items, database):
    """
    Prints a formatted invoice based on the items purchased.
    """
    print("\n" + "="*60)
    print(" " * 20 + "TECH SOLUTIONS LTD.")
    print(" " * 22 + "SALES INVOICE")
    print("="*60)
    
    # Header row
    print(f"{'Code':<8} {'Product Name':<25} {'Price':>10} {'Qty':>5} {'Total':>10}")
    print("-" * 60)
    
    grand_total = 0.0
    for code, quantity in items:
        product = database[code]
        price = product["price"]
        total_price = price * quantity
        grand_total += total_price
        
        print(f"{code:<8} {product['name']:<25} {price:>10.2f} {quantity:>5} {total_price:>10.2f}")
    
    print("-" * 60)
    print(f"{'GRAND TOTAL:':<48} ${grand_total:>10.2f}")
    print("="*60)
    print("Thank you for your business!\n")

def main():
    """
    Main program loop to handle multiple invoices and product entries.
    """
    products = get_product_database()
    
    while True:
        invoice_items = []
        
        print("\n--- Start New Sale ---")
        
        while True:
            # 1. Prompt for product code
            while True:
                code = input("Enter product code: ").strip().upper()
                if code in products:
                    break
                else:
                    print(f"Error: Product code '{code}' not found. Please try again.")
            
            # 2. Prompt for quantity
            while True:
                try:
                    qty_input = input(f"Enter quantity for {products[code]['name']}: ")
                    quantity = int(qty_input)
                    if quantity > 0:
                        break
                    else:
                        print("Error: Quantity must be greater than zero.")
                except ValueError:
                    print("Error: Please enter a valid numeric quantity.")
            
            # Add to current invoice list
            invoice_items.append((code, quantity))
            
            # 3. Ask to add another product
            add_more = input("Add another product? (y/n): ").strip().lower()
            if add_more != 'y':
                break
        
        # 4. Generate and print the invoice
        if invoice_items:
            print_invoice(invoice_items, products)
        
        # 5. Ask to create another invoice
        another_invoice = input("Create another invoice? (y/n): ").strip().lower()
        if another_invoice != 'y':
            print("Terminating program. Goodbye!")
            break

if __name__ == "__main__":
    main()
