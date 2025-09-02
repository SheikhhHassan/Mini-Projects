from flask import Flask, request, render_template

app = Flask(__name__)

# Currency Converter Logic
def cur_converter(amount, from_curr, to_curr):
    rates = {
        "PKR": {"USD": amount/280, "EUR": amount/350},
        "USD": {"PKR": amount*280, "EUR": amount*0.8},
        "EUR": {"PKR": amount*350, "USD": amount/0.8}
    }
    return rates.get(from_curr, {}).get(to_curr, "Invalid Currency")

# Home Route
@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    currencies = ["PKR", "USD", "EUR"]  # dropdown options
    if request.method == "POST":
        try:
            amount = float(request.form.get("amount", 0))
            from_curr = request.form.get("from_curr")
            to_curr = request.form.get("to_curr")
            result = cur_converter(amount, from_curr, to_curr)
            
            # make result prettier
            if isinstance(result, (float, int)):
                result = f"{amount} {from_curr} = {result:.2f} {to_curr}" 
    
        except Exception as e:
            result = f"Error: {str(e)}"
    
    return render_template("home.html", result=result, currencies=currencies)

if __name__ == "__main__":
    app.run(debug=True)
