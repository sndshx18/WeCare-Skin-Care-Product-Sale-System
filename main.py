from read import read_products, display_products
from operation import process_transaction, restock_products, add_product, remove_product

# This is the main program that runs the WeCare Skin Care Product Sale System.
def main():
    file_path = "products.txt"
    print("Welcome to WeCare's Skin Care Product Sale System!")
    
    # Load products from the file
    products = read_products(file_path)
    if not products:
        print("No products loaded. You can add some using option 4.")
    
    while True:
        print("\nWhat would you like to do today?")
        print("1. View all products")
        print("2. Process a customer purchase")
        print("3. Restock products")
        print("4. Add a new product")
        print("5. Remove a product")
        print("6. Exit the system")
        
        choice = input("Please enter your choice (1-6): ").strip()
        
        if choice == '1':
            if products:
                display_products(products)
            else:
                print("No products available yet. Try adding some with option 4!")
        
        elif choice == '2':
            if products:
                process_transaction(products, file_path)
            else:
                print("No products available to sell. Add some first with option 4.")
        
        elif choice == '3':
            if products:
                restock_products(products, file_path)
            else:
                print("No products to restock. Add some first with option 4.")
        
        elif choice == '4':
            add_product(products, file_path)
        
        elif choice == '5':
            if products:
                remove_product(products, file_path)
            else:
                print("No products to remove. Try adding some with option 4.")
        
        elif choice == '6':
            print("Thank you for using WeCare's system. Goodbye!")
            break
        
        else:
            print("Oops! Please choose a number between 1 and 6.")

if __name__ == "__main__":
    main()