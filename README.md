🌍 Metric Conversion Tool

This Python project is a simple yet versatile Metric Conversion Tool that allows users to seamlessly convert between different units — including distance, weight, temperature, and currency.

It provides a beginner-friendly interface for learning the fundamentals of Python functions, control flow, and user input handling.

⚙️ Features

✅ Convert kilometers ↔ miles
✅ Convert kilograms ↔ pounds
✅ Convert Celsius ↔ Fahrenheit
✅ Convert USD ↔ INR (with customizable exchange rate)
✅ User-friendly menu-based interface
✅ Clean and modular code with reusable functions

🧠 Concepts Demonstrated

Python Functions and Return Values

Conditional Statements (if-elif-else)

Infinite Loops and Exit Conditions

Type Casting and User Input Handling

Formatted Output and String Interpolation

🚀 How to Run

Clone the repository or download the Python file:

git clone https://github.com/yourusername/conversion-tool.git
cd conversion-tool


Run the program:

python conversion.py


Follow the on-screen menu to choose a conversion type.

🧩 Example Usage
📏 Metric Conversion Tool 📏
1) Kilometers to Miles
2) Miles to Kilometers
3) Kilograms to Pounds
4) Pounds to Kilograms
5) Celsius to Fahrenheit
6) Fahrenheit to Celsius
7) Dollar to Rupees
8) Rupees to Dollars
9) Exit

Choose a conversion (1-7): 1
Enter distance in kilometers: 10
10 km is 6.21 miles

🪙 Currency Conversion Note

The default exchange rate used is 1 USD = ₹83.20, but you can modify it directly in the code:

def usd_to_inr(usd):
    return usd * 83.20

🌠 Future Enhancements

Add more unit categories (e.g., time, volume, speed).

Create a GUI using tkinter or a web version using Streamlit.

Add real-time currency rates via an API.
