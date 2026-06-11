import tkinter as tk
from tkinter import messagebox

# Product catalog
products = {
    "Electronics": {"Phone": 15000, "Laptop": 45000, "Headphones": 2000},
    "Clothing": {"T-Shirt": 500, "Jeans": 1200, "Jacket": 2500}
}

shipping_cost_by_location = {"Local": 50, "Regional": 150, "National": 300}
discount_threshold = 5
discount_rate = 0.10
tax_rate = 0.05

cart = {}

# GUI setup
root = tk.Tk()
root.title("Online Store Management System")
root.geometry("700x600")

tk.Label(root, text="Select Products", font=("Arial", 16)).pack()

# Frame for product entries
product_frame = tk.Frame(root)
product_frame.pack()

entries = {}  # to store quantity inputs

def create_product_widgets():
    for category, items in products.items():
        cat_label = tk.Label(product_frame, text=category, font=("Arial", 14, "bold"))
        cat_label.pack()
        for item, price in items.items():
            row = tk.Frame(product_frame)
            row.pack(anchor="w")
            tk.Label(row, text=f"{item} (₹{price})", width=20, anchor="w").pack(side=tk.LEFT)
            qty_entry = tk.Entry(row, width=5)
            qty_entry.pack(side=tk.LEFT)
            entries[item] = (price, qty_entry)

create_product_widgets()

# Delivery and total
tk.Label(root, text="Select Delivery Location:", font=("Arial", 14)).pack(pady=10)
location_var = tk.StringVar(value="Local")
tk.OptionMenu(root, location_var, *shipping_cost_by_location.keys()).pack()

# Output label
output_label = tk.Label(root, text="", font=("Arial", 12), justify=tk.LEFT)
output_label.pack(pady=10)

def calculate_total():
    cart.clear()
    total_items = 0
    subtotal = 0

    for item, (price, entry) in entries.items():
        try:
            qty = int(entry.get())
            if qty > 0:
                cart[item] = {"price": price, "quantity": qty}
                total_items += qty
                subtotal += price * qty
        except ValueError:
            continue

    if total_items == 0:
        messagebox.showwarning("Empty Cart", "Please enter quantity for at least one item.")
        return

    # Discount
    discount = subtotal * discount_rate if total_items >= discount_threshold else 0
    tax = (subtotal - discount) * tax_rate
    shipping = shipping_cost_by_location.get(location_var.get(), 300)
    total = subtotal - discount + tax + shipping

    # Show summary
    summary = "----- Order Summary -----\n"
    for item, details in cart.items():
        summary += f"{item} x{details['quantity']} = ₹{details['price'] * details['quantity']}\n"
    summary += f"\nSubtotal: ₹{subtotal}"
    summary += f"\nDiscount: -₹{discount:.2f}"
    summary += f"\nTax (5%): ₹{tax:.2f}"
    summary += f"\nShipping: ₹{shipping}"
    summary += f"\nTotal: ₹{total:.2f}"
    output_label.config(text=summary)

    # Save for checkout
    cart['final'] = {'subtotal': subtotal, 'discount': discount, 'tax': tax, 'shipping': shipping, 'total': total}

def checkout():
    if not cart:
        messagebox.showinfo("No Order", "Please calculate total before checking out.")
        return

    answer = messagebox.askyesno("Confirm Checkout", "Do you want to proceed to checkout?")
    if answer:
        messagebox.showinfo("Order Confirmed", "Thank you! Your order has been placed.")
        root.destroy()
    else:
        messagebox.showinfo("Order Cancelled", "You cancelled your order.")

# Buttons
tk.Button(root, text="Calculate Total", command=calculate_total, bg="lightblue").pack(pady=5)
tk.Button(root, text="Checkout", command=checkout, bg="lightgreen").pack()

root.mainloop()
