# Task 5
import matplotlib.pyplot as plt

sales_data = [25, 32, 29, 35, 41, 40, 45, 38, 50, 55, 60, 70]  # in thousands
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Calculations
total_sales = sum(sales_data)
average_sales = total_sales / len(sales_data)
max_sales = max(sales_data)
max_month = months[sales_data.index(max_sales)]

print(f"Total Sales: {total_sales}k")
print(f"Average Sales: {average_sales:.2f}k")
print(f"Highest Sales: {max_sales}k in {max_month}")

# Plot
plt.figure(figsize=(10,5))
plt.plot(months, sales_data, marker='o', label="Monthly Sales")
plt.title("Monthly Sales Data")
plt.xlabel("Months")
plt.ylabel("Sales (in thousands)")

# Highlight max sales
plt.scatter(max_month, max_sales, color='red', label='Highest Sales', s=100)
plt.legend()
plt.grid(True)
plt.show()
