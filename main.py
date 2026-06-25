import csv
import numpy as np

sales = []

def save_sales():
    with open("sales.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Product Name", "Quantity", "Price", "Revenue"]
        )

        writer.writeheader()
        writer.writerows(sales)

def load_sales():
    global sales

    try:
        with open("sales.csv", "r") as file:
            reader = csv.DictReader(file)

            sales = []

            for row in reader:
                sales.append({
                    "Product Name": row["Product Name"],
                    "Quantity": int(row["Quantity"]),
                    "Price": int(row["Price"]),
                    "Revenue": int(row["Revenue"])
                })

    except FileNotFoundError:
        sales = []


def add_sales_record():
    name = input("Enter the product name: ")
    quantity = int(input("Enter the quantity sold: "))
    price = int(input("Enter the price per unit: "))

    revenue = price * quantity

    record = {
        "Product Name": name,
        "Quantity": quantity,
        "Price": price,
        "Revenue": revenue
    }
    
    sales.append(record)
    save_sales()

    print("The records are added successfully!")

def view_records():
    if not sales:
        print("No sales record found")
        return
    
    for record in sales:
        print(record)
    
def total_revenue():
    if not sales:
        print("No sales record found")
        return
    
    revenues = np.array([record["Revenue"] for record in sales])
    total_revenue = np.sum(revenues)
    print(f"Total Revenue: {total_revenue}")

def total_sales():
    if not sales:
        print("No sales record found")
        return
    
    quantities = np.array([record["Quantity"] for record in sales])
    total_sales = np.sum(quantities)
    print(f"Total sales: {total_sales}")

def average_revenue():
    if not sales:
        print("No sales record found")
        return
    
    revenues = np.array([record["Revenue"] for record in sales])
    average_revenue = np.mean(revenues)
    print(f"Average Revenue: {average_revenue}")

def highest_selling():
    if not sales:
        print("No sales record found")
        return
    
    revenues = np.array([record["Revenue"] for record in sales])
    index = np.argmax(revenues)
    print(f"The Highest Selling Product: {sales[index]['Product Name']}")
    print(f"Revenue: {sales[index]['Revenue']}")
    
def lowest_selling():
    if not sales:
        print("No sales record found")
        return
    
    revenues = np.array([record["Revenue"] for record in sales])
    index = np.argmin(revenues)
    print(f"The Lowest Selling Product: {sales[index]['Product Name']}")
    print(f"Revenue: {sales[index]['Revenue']}")

def revenue_report():
    if not sales:
        print("No sales record found")
        return
    
    print("=====Revenue Report=====")
    for record in sales:
        print(f"Product Name: {record['Product Name']}")
        print(f"Revenue: {record['Revenue']}")

def main():
    while True:
        print("\n=====Sales Data Analyzer=====")
        print("1. Add Sales Record: ")
        print("2. View Sales Record: ")
        print("3. Calculate Total Revenue: ")
        print("4. Total Sales: ")
        print("5. Average Revenue: ")
        print("6. Highest Selling Product: ")
        print("7. Lowest selling Product: ")
        print("8. Revenue Report: ")
        print("9. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter the valid number")
            continue

        if choice == 1:
            add_sales_record()

        elif choice == 2:
            view_records()

        elif choice == 3:
            total_revenue()

        elif choice == 4:
            total_sales()

        elif choice == 5:
            average_revenue()

        elif choice == 6:
            highest_selling()
            
        elif choice == 7:
            lowest_selling()

        elif choice == 8:
            revenue_report()
        
        elif choice == 9:
            print("Closing the program")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    load_sales()
    main()
            


