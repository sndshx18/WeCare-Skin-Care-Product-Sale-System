from datetime import datetime

# This function creates a unique filename for invoices using the current timestamp.
def generate_invoice_filename(prefix):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # Format like 20250502_143022
    return f"{prefix}_{timestamp}.txt"

# This function writes a customer invoice to a text file with transaction details, including discount.
def write_customer_invoice(filename, customer_name, cart, total_amount, discount_percent, discount_amount, discounted_total):
    try:
        with open(filename, 'w') as f:
            f.write("WeCare Customer Invoice\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Customer Name: {customer_name}\n")
            f.write("-" * 50 + "\n")
            f.write(f"{'Product':<15} {'Brand':<10} {'Bought':<8} {'Free':<8} {'Price':<10}\n")
            f.write("-" * 50 + "\n")
            
            # Write each item in the cart
            for item in cart:
                f.write(f"{item['name']:<15} {item['brand']:<10} {item['quantity']:<8} {item['free_items']:<8} {item['selling_price']:<10.2f}\n")
            
            f.write("-" * 50 + "\n")
            f.write(f"Subtotal: {total_amount:.2f}\n")
            f.write(f"Discount ({discount_percent:.1f}%): -{discount_amount:.2f}\n")
            f.write(f"Total Amount: {discounted_total:.2f}\n")
        
        print(f"Great! Your invoice has been saved as {filename}")
    
    except Exception as e:
        print(f"Oh no! Couldn't create the invoice: {e}")

# This function writes a restock invoice for products purchased from a vendor.
def write_restock_invoice(filename, vendor_name, restock_items):
    try:
        # Calculate total cost of restocked items
        total_cost = sum(item['quantity'] * item['cost_price'] for item in restock_items)
        
        with open(filename, 'w') as f:
            f.write("WeCare Restock Invoice\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Vendor Name: {vendor_name}\n")
            f.write("-" * 50 + "\n")
            f.write(f"{'Product':<15} {'Brand':<10} {'Quantity':<10} {'Cost':<10}\n")
            f.write("-" * 50 + "\n")
            
            # Write each restocked item
            for item in restock_items:
                f.write(f"{item['name']:<15} {item['brand']:<10} {item['quantity']:<10} {item['cost_price']:<10.2f}\n")
            
            f.write("-" * 50 + "\n")
            f.write(f"Total Cost: {total_cost:.2f}\n")
        
        print(f"Awesome! Restock invoice saved as {filename}")
    
    except Exception as e:
        print(f"Sorry, couldn't create the restock invoice: {e}")

# This function updates the product file with the latest product details, including updated quantities.
def update_product_file(products, file_path):
    try:
        with open(file_path, 'w') as file:
            # Write each product back to the file, preserving the current quantity
            for product in products:
                file.write(f"{product['name']},{product['brand']},{product['quantity']},{product['cost_price']},{product['country']}\n")
        
        print("Product inventory updated successfully!")
    
    except Exception as e:
        print(f"Oops! Couldn't update the product file: {e}")