from pyscript import document

# Prices for each menu item
prices = {
    "MENUITEM1": 115,
    "MENUITEM2": 160,
    "MENUITEM3": 95
}
# Names for each menu item
names = {
    "MENUITEM1": "Pasteeccino",
    "MENUITEM2": "Cookies and Cream Frappé",
    "MENUITEM3": "Shiloh Coffee"
}

# Function that shows inputted name, address, phone number, selected items, and total price
def submit_order(event=None):
    name = document.getElementById("NAME").value
    address = document.getElementById("ADDRESS").value
    phone = document.getElementById("PHONE").value

    selected_items = []
    total = 0

    # Uses the checkbox that was checked to determine selected items and calculate total price
    for item_id in prices:
        checkbox = document.getElementById(item_id)
        if checkbox.checked:
            selected_items.append(names[item_id])
            total += prices[item_id]

    items_str = ", ".join(selected_items) if selected_items else "None"

    message = f"""
    Greetings {name},<br>
    Delivering to {address}! We'll be calling {phone} shortly to confirm order arrival.<br>
    You have ordered: {items_str}<br>
    Total price: ₱{total}<br>
    Energize, Satisfy!
    """
    document.getElementById("output").innerHTML = message