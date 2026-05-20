import matplotlib.pyplot as plt
Order_ID = ["ORD001","ORD002","ORD003","ORD004","ORD005",
            "ORD006","ORD007","ORD008","ORD009","ORD010",
            "ORD011","ORD012","ORD013","ORD014","ORD015",
            "ORD016","ORD017","ORD018","ORD019","ORD020"]

Price=[2166,40066,3338,26138,32631,26444,9807,38398,17269,41961,4552,13865,14205,28608,19642,15346,15978,9186,8209,7955]

plt.bar(Order_ID, Price) 
plt.ylabel("Price")
plt.xlabel("Order_ID")
plt.title("Amazon Sales Report")
plt.xticks(rotation=45)
plt.show()