from read import display_products
from write import write_customer_invoice, write_restock_invoice, update_product_file, generate_invoice_filename

# This function handles customer purchases, applying the "buy three get one free" policy and an optional discount.
def process_transaction(products, file_path):
    customer_name = input("\nPlease enter the customer's name: ").strip()
    if not customer_name:
        print("Sorry, the customer's name can't be empty. Let's try again.")
        return
    
    cart = []
    total_amount = 0
    
    print("\nLet's start shopping!")
    while True:
        display_products(products)
        product_name = input("Which product would you like to buy? (Type 'done' to finish): ").strip()
        if product_name.lower() == 'done':
            break
        
        # Find the product in the inventory
        product = next((p for p in products if p['name'].lower() == product_name.lower()), None)
        if not product:
            print("Oops! That product doesn't exist. Please try another name.")
            continue
        
        try:
            quantity = int(input(f"How many {product['name']} would you like to buy? "))
            if quantity <= 0:
                raise ValueError("Please enter a positive number.")
            if quantity > product['quantity']:
                print(f"Sorry, we only have {product['quantity']} {product['name']} in stock.")
                continue
            
            # Apply "buy three get one free" policy for the invoice
            free_items = quantity // 3  # Get 1 free for every 3 bought
            # Only check if purchased quantity is available (free items not deducted from stock)
            if quantity > product['quantity']:
                print(f"Not enough stock to fulfill {quantity} items.")
                continue
            
            # Calculate selling price (200% markup)
            selling_price = product['cost_price'] * 3
            cart.append({
                'name': product['name'],
                'brand': product['brand'],
                'quantity': quantity,
                'free_items': free_items,
                'selling_price': selling_price
            })
            total_amount += quantity * selling_price  # Only charge for bought items
            # Decrease the product quantity in the inventory by only the purchased amount
            product['quantity'] -= quantity  # Deduct only the bought quantity
            print(f"Added {quantity} {product['name']} (plus {free_items} free) to the cart! Stock now: {product['quantity']}")
        
        except ValueError as e:
            print(f"Uh-oh! {e} Please try again.")
    
    if not cart:
        print("No items were added to the cart. Let's start over.")
        return
    
    # Prompt for discount percentage
    try:
        discount_percent = float(input("Enter discount percentage (0-100, enter 0 for no discount): "))
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Discount percentage must be between 0 and 100.")
        discount_amount = total_amount * (discount_percent / 100)
        discounted_total = total_amount - discount_amount
    except ValueError as e:
        print(f"Invalid input: {e}. Proceeding with no discount.")
        discount_percent = 0
        discount_amount = 0
        discounted_total = total_amount
    
    # Generate and save the invoice, then update the product file with new quantities
    invoice_file = generate_invoice_filename("customer_invoice")
    write_customer_invoice(invoice_file, customer_name, cart, total_amount, discount_percent, discount_amount, discounted_total)
    update_product_file(products, file_path)

# This function handles restocking products from a vendor.
def restock_products(products, file_path):
    vendor_name = input("\nPlease enter the vendor's name: ").strip()
    if not vendor_name:
        print("Sorry, the vendor's name can't be empty. Let's try again.")
        return
    
    restock_items = []
    print("\nLet's restock some products!")
    while True:
        display_products(products)
        product_name = input("Which product would you like to restock? (Type 'done' to finish): ").strip()
        if product_name.lower() == 'done':
            break
        
        product = next((p for p in products if p['name'].lower() == product_name.lower()), None)
        if not product:
            print("Oops! That product doesn't exist. Please try another name.")
            continue
        
        try:
            quantity = int(input(f"How many {product['name']} would you like to restock? "))
            if quantity <= 0:
                raise ValueError("Please enter a positive number.")
            
            cost_price = float(input(f"Enter the new cost price for {product['name']} (or 0 to keep {product['cost_price']}): "))
            if cost_price < 0:
                raise ValueError("Cost price can't be negative.")
            if cost_price > 0:
                product['cost_price'] = cost_price
            
            # Increase the product quantity in the inventory
            product['quantity'] += quantity
            restock_items.append({
                'name': product['name'],
                'brand': product['brand'],
                'quantity': quantity,
                'cost_price': product['cost_price']
            })
            print(f"Restocked {quantity} {product['name']} successfully! New stock: {product['quantity']}")
        
        except ValueError as e:
            print(f"Uh-oh! {e} Please try again.")
    
    if not restock_items:
        print("No items were restocked. Let's start over.")
        return
    
    # Generate and save the restock invoice, then update the product file with new quantities
    invoice_file = generate_invoice_filename("restock_invoice")
    write_restock_invoice(invoice_file, vendor_name, restock_items)
    update_product_file(products, file_path)

# This function lets you add a new product to the inventory.
def add_product(products, file_path):
    print("\nLet's add a new product to WeCare's inventory!")
    try:
        name = input("What's the product name? ").strip()
        if not name:
            raise ValueError("The product name can't be empty.")
        if any(p['name'].lower() == name.lower() for p in products):
            raise ValueError(f"{name} is already in the inventory.")
        
        brand = input("What's the brand name? ").strip()
        if not brand:
            raise ValueError("The brand name can't be empty.")
        
        quantity = int(input("How many units are you adding? "))
        if quantity < 0:
            raise ValueError("Quantity can't be negative.")
        
        cost_price = float(input("What's the cost price per unit? "))
        if cost_price <= 0:
            raise ValueError("Cost price must be a positive number.")
        
        country = input("What's the country of origin? ").strip()
        if not country:
            raise ValueError("Country can't be empty.")
        
        # Create and add the new product with the initial quantity
        product = {
            'name': name,
            'brand': brand,
            'quantity': quantity,  # Set the initial quantity
            'cost_price': cost_price,
            'country': country
        }
        products.append(product)
        update_product_file(products, file_path)
        print(f"Yay! {name} by {brand} has been added to the inventory with {quantity} units!")
    
    except ValueError as e:
        print(f"Sorry, something's not right: {e}")
    except Exception as e:
        print(f"Oops! Couldn't add the product: {e}")

# This function removes a product from the inventory.
def remove_product(products, file_path):
    print("\nLet's remove a product from the inventory.")
    display_products(products)
    product_name = input("Which product would you like to remove? ").strip()
    
    product = next((p for p in products if p['name'].lower() == product_name.lower()), None)
    if not product:
        print("Sorry, that product doesn't exist. Please check the name and try again.")
        return
    
    confirm = input(f"Are you sure you want to remove {product['name']}? (yes/no): ").strip().lower()
    if confirm != 'yes':
        print("No worries, the product won't be removed.")
        return
    
    products.remove(product)
    update_product_file(products, file_path)
    print(f"Done! {product['name']} has been removed from the inventory.")