 # Claculator: having functions, Add, Sub, Multipy, Divide.
from flask import Flask, request, render_template

app = Flask(__name__)


# Calculator Logic
def calculator(op1, op2, operation):
    operations = {
        'ADD' : op1 + op2,
        'SUB' : op1 - op2,
        'MULTIPLY' : op1 * op2,
        'DIVIDE' : op1 / op2
    }
    return operations.get(operation, "Invalid Operaion")


# Home Route
@app.route("/", methods = ["POST", "GET"])
def home():
    result1 = ""
    operations = ['ADD', 'SUB', 'MULTIPLY', 'DIVIDE']
    if request.method == "POST":
        try:
            ope1 = int(request.form.get("op1", 0))
            ope2 = int(request.form.get("op2", 0))
            ope = request.form.get("operations")
            result1 = calculator(ope1, ope2, ope)

            # make result prettier
            if isinstance(result, (int)):
                result1 = f"{ope1} {ope} {ope2} = {result1}"

        except Exception as e:
            result = f"Error: {str(e)} "            

    return render_template("home.html", result1=result1, operations=operations)

if __name__ == ("__main__"):
    app.run(debug=True)            