def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): Original price of the item
        discount_percent (float): Discount percentage (0-100)
    
    Returns:
        float: Final price after discount (if applicable)
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Main program to interact with user
def main():
    try:
        # Get user input
        original_price = float(input("Enter the original price of the item: $"))
        discount_percentage = float(input("Enter the discount percentage: "))
        
        # Validate inputs
        if original_price < 0:
            print("Error: Price cannot be negative.")
            return
        if discount_percentage < 0 or discount_percentage > 100:
            print("Error: Discount percentage must be between 0 and 100.")
            return
        
        # Calculate final price
        final_price = calculate_discount(original_price, discount_percentage)
        
        # Display results
        print(f"\nOriginal Price: ${original_price:.2f}")
        print(f"Discount Percentage: {discount_percentage}%")
        
        if discount_percentage >= 20:
            discount_amount = original_price - final_price
            print(f"Discount Applied: ${discount_amount:.2f}")
            print(f"Final Price after {discount_percentage}% discount: ${final_price:.2f}")
        else:
            print("No discount applied (discount must be 20% or higher)")
            print(f"Final Price: ${final_price:.2f}")
            
    except ValueError:
        print("Error: Please enter valid numbers for price and discount percentage.")

# Alternative simpler version without validation
def simple_version():
    """Simpler version without extensive error handling"""
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))
    
    final_price = calculate_discount(original_price, discount_percentage)
    
    if discount_percentage >= 20:
        print(f"Final price after {discount_percentage}% discount: ${final_price:.2f}")
    else:
        print(f"No discount applied. Original price: ${final_price:.2f}")

# Run the program
if __name__ == "__main__":
    main()
    # Uncomment the line below to use the simpler version
    # simple_version()