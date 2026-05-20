import matplotlib.pyplot as plt
Order_ID = ["ORD001","ORD002","ORD003","ORD004","ORD005",
            "ORD006","ORD007","ORD008","ORD009","ORD010",
            "ORD011","ORD012","ORD013","ORD014","ORD015",
            "ORD016","ORD017","ORD018","ORD019","ORD020"]

Product = ["Keyboard","Mouse","Keyboard","Headphones","Headphones",
           "Mobile","Mobile","Laptop","Monitor","Headphones",
           "Headphones","Monitor","Monitor","Monitor","Keyboard",
           "Headphones","Mobile","Keyboard","Headphones","Headphones"]

plt.figure(figsize=(15,5))

plt.plot(Order_ID, Product, marker='o')

# Show every 2nd label
plt.xticks(Order_ID[::2], rotation=45)
plt.ylabel("Product")
plt.xlabel("Order_ID")
plt.title("Amazon Sales Report")
plt.show()