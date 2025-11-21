import os

# This function reads product details from a text file and stores them in a list of dictionaries.
# Each product has a name, brand, quantity, cost price, and country of origin.
def read_products(file_path):
    products = []
    try:
        # Check if the file exists to avoid surprises
        if not os.path.exists(file_path):
            raise FileNotFoundError("Product file not found. Please create 'products.txt'.")
        
        # Open and read the file line by line
        with open(file_path, 'r') as file:
            for line in file:
                # Split each line into parts (expecting 5: name, brand, quantity, cost_price, country)
                parts = line.strip().split(',')
                if len(parts) != 5:
                    print(f"Oops! The line '{line.strip()}' doesn't have the right format. Skipping it.")
                    continue
                
                try:
                    # Create a dictionary for the product, including its current quantity
                    product = {
                        'name': parts[0].strip(),
                        'brand': parts[1].strip(),
                        'quantity': int(parts[2].strip()),  # Quantity loaded from file
                        'cost_price': float(parts[3].strip()),
                        'country': parts[4].strip()
                    }
                    products.append(product)
                except ValueError:
                    print(f"Hmm, there's an issue with numbers in '{line.strip()}'. Skipping it.")
        
        return products
    
    except Exception as e:
        print(f"Sorry, something went wrong while reading the file: {e}")
        return []

# This function displays all products in a neat table, showing the selling price (200% markup).
def display_products(products):
    print("\nHere's what's in stock at WeCare:")
    print("-" * 70)
    print(f"{'Product Name':<20} {'Brand':<15} {'Stock':<10} {'Selling Price':<15} {'Country':<15}")
    print("-" * 70)
    
    # Loop through each product and calculate the selling price
    for product in products:
        selling_price = product['cost_price'] * 3  # 200% markup means cost_price * 3
        print(f"{product['name']:<20} {product['brand']:<15} {product['quantity']:<10} {selling_price:<15.2f} {product['country']:<15}")
    
    print("-" * 70)