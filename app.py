from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate_bmi_post():
    weight = float(request.form.get("weight"))
    height = float(request.form.get("height"))
    bmi = weight / (height ** 2)

    if(bmi < 18.5):
        bmi_category = "Underweight"
    elif(bmi >= 18.5 and bmi < 25):
        bmi_category = "Normal weight"  
    elif(bmi >= 25 and bmi < 30):
        bmi_category = "Overweight"
    else:        
        bmi_category = "Obese" 

    return render_template("bmi.html", bmi=round(bmi, 2), bmi_category=bmi_category, weight=weight, height=height)

@app.route("/bmi/<float:weight>/<float:height>")
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    
    if(bmi < 18.5):
        bmi_category = "Underweight"
    elif(bmi >= 18.5 and bmi < 25):
        bmi_category = "Normal weight"  
    elif(bmi >= 25 and bmi < 30):
        bmi_category = "Overweight"
    else:        
        bmi_category = "Obese"
    
    return render_template("bmi.html", bmi=round(bmi, 2), bmi_category=bmi_category, weight=weight, height=height)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
