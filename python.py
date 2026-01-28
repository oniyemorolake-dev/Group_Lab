# Constants
BAGS_PER_BOX = 20
TEA_PRICE_PER_BAG = 0.45
COFFEE_PRICE_PER_KG = 18.50
TEA_DISCOUNT_THRESHOLD = 10  # boxes
COFFEE_DISCOUNT_THRESHOLD = 25  # kg
TEA_DISCOUNT_RATE = 0.15
COFFEE_DISCOUNT_RATE = 0.10
GST_AB = 0.05
GST_BC = 0.05
GST_ON = 0.13
GST_DEFAULT = 0.15

# Display menu
print("C: Coffee Beans")
print("T: Tea Boxes")

# Get product choice
choice = input("Please select one of the above options: ")

# Validate choice
if choice != 'c' and choice != 'C' and choice != 't' and choice != 'T':
    print("Invalid input, you should enter c/C or t/T")
    exit()

# Get quantity
if choice == 'c' or choice == 'C':
    quantity = float(input("Enter number of coffee kilograms: "))
    if quantity <= 0:
        print("Error: Number of coffee kg must be > 0")
        exit()
else:
    quantity = float(input("Enter number of tea boxes: "))
    if quantity <= 0:
        print("Error: Number of tea boxes must be > 0")
        exit()

# Get province
province = input("Enter province: ")
province = province.upper()

# Determine GST rate
if province == "AB" or province == "BC":
    gst_rate = GST_AB
elif province == "ON":
    gst_rate = GST_ON
else:
    gst_rate = GST_DEFAULT

# Calculate costs based on product
if choice == 'c' or choice == 'C':
    product_name = "Coffee Beans"
    price_before_discount = quantity * COFFEE_PRICE_PER_KG
    
    # Apply discount if applicable
    if quantity > COFFEE_DISCOUNT_THRESHOLD:
        discount_amount = price_before_discount * COFFEE_DISCOUNT_RATE
        price_after_discount = price_before_discount - discount_amount
    else:
        discount_amount = 0
        price_after_discount = price_before_discount
else:
    product_name = "Tea Boxes"
    total_bags = quantity * BAGS_PER_BOX
    price_before_discount = total_bags * TEA_PRICE_PER_BAG
    
    # Apply discount if applicable
    if quantity > TEA_DISCOUNT_THRESHOLD:
        discount_amount = price_before_discount * TEA_DISCOUNT_RATE
        price_after_discount = price_before_discount - discount_amount
    else:
        discount_amount = 0
        price_after_discount = price_before_discount

# Calculate GST and total
gst_amount = price_after_discount * gst_rate
total_price = price_after_discount + gst_amount

# Display results
print("\n" + "="*70)
print(f"{'Product':<20} {'Quantity':<12} {'Price':<15} {'Discount':<15} {'GST':<12} {'Total':<12}")
print("="*70)
print(f"{product_name:<20} {quantity:<12.2f} ${price_before_discount:<14.2f} ${discount_amount:<14.2f} ${gst_amount:<11.2f} ${total_price:<11.2f}")
print("="*70)
