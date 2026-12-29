from tkinter import Tk, Label, Button, CENTER, Canvas, PhotoImage, StringVar, NW
from tkinter import ttk, messagebox

class resturentordermanegment:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management App")

        self.menu_items = {
            "Fries Meals": 2,
            "Lunch Meal": 2,
            "Burger Meal": 3,
            "Pizza Meal": 4,
            "Cheese Burger": 2.5,
            "Drinks": 1
        }

        self.exchange_rate = 82

        self.setup_background(root)

        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        ttk.Label(frame, text="Restaurant Order Management",
                  font=("Arial", 20, "bold")).grid(
                  row=0, column=0, columnspan=6, padx=10, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        # Horizontal menu items
        for i, (item, price) in enumerate(self.menu_items.items()):

            label = ttk.Label(frame, text=f"{item}\n(${price})",
                              font=("Arial", 12, "bold"),
                              anchor=CENTER)

            label.grid(row=1, column=i, padx=8, pady=10)

            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=8)
            quantity_entry.grid(row=2, column=i, padx=8, pady=5)

            self.menu_quantities[item] = quantity_entry

        # Currency selection
        self.currency_var = StringVar()

        ttk.Label(frame, text="Currency:",
                  font=("Arial", 12)).grid(
                  row=3, column=2, padx=10, pady=10)

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=10,
            values=("USD", "INR")
        )

        currency_dropdown.grid(row=3, column=3, padx=10, pady=10)

        currency_dropdown.current(0)
        self.currency_var.trace("w", self.update_menu_price)

        # Place order button
        order_button = ttk.Button(
            frame, text="Place Order", command=self.place_order
        )

        order_button.grid(
            row=4, column=0, columnspan=6, padx=10, pady=10
        )

    # Background image
    def setup_background(self, root):
        bg_width, bg_height = 1000, 600

        canvas = Canvas(root, width=bg_width, height=bg_height)
        canvas.pack()

        original_image = PhotoImage(file="background (1).png")

        x = max(1, original_image.width() // bg_width)
        y = max(1, original_image.height() // bg_height)

        background_image = original_image.subsample(x, y)

        canvas.create_image(0, 0, anchor=NW, image=background_image)
        canvas.image = background_image

    # Update menu price
    def update_menu_price(self, *args):
        currency = self.currency_var.get()

        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item}\n({symbol}{price:.2f})")

    # Place order function
    def place_order(self):
        currency = self.currency_var.get()

        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        total_cost = 0
        order_summary = ""

        for item, entry in self.menu_quantities.items():
            quantity = entry.get()

            if quantity == "":
                quantity = 0

            elif quantity.isdigit():
                quantity = int(quantity)

            else:
                messagebox.showerror(
                    "Error", "Please enter valid quantities."
                )
                return

            if quantity > 0:
                price = self.menu_items[item] * rate
                cost = quantity * price
                total_cost += cost

                order_summary += (
                    f"{item}: {quantity} x {symbol}{price:.2f}"
                    f" = {symbol}{cost:.2f}\n"
                )

        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Placed", order_summary)

        else:
            messagebox.showerror(
                "Error", "Please order at least one item."
            )


# Main block to run the app
if __name__ == "__main__":
    root = Tk()
    app = resturentordermanegment(root)
    root.geometry("1000x600")
    root.mainloop()