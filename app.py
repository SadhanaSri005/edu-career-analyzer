from flask import Flask,render_template,request
import matplotlib.pyplot as plt
import os

app =Flask(__name__)
#home page 

@app.route("/")
def home():
    return render_template("index.html")
#predict route
@app.route("/predict",methods=["POST"])
def predict():

    name = request.form["name"]
    Math = int(request.form["Math"])
    Science = int(request.form["Science"])
    English = int(request.form["English"])
    interest = request.form["interest"].lower()
    if Math < 0 or Math > 100 or Science < 0 or Science > 100 or English < 0 or English > 100:
     return "Marks should be between 0 and 100."

    total = Math + Science + English
    avg = total / 3

    # Career Recommendation Logic
    if avg >= 80:
        if interest == "coding":
            result = "Excellent Performance! Recommended Career: Software Engineer"
        elif interest == "ai":
            result = "Excellent Performance! Recommended Career: AI / Machine Learning Engineer"
        elif interest == "data":
            result = "Excellent Performance! Recommended Career: Data Analyst"
        elif interest == "design":
            result = "Excellent Performance! Recommended Career: UI/UX Designer"
        elif interest == "sports":
            result = "Excellent Performance! Recommended Career: Sports Analyst"
        else:
            result = "Excellent Performance! Explore careers based on your interests."

    elif avg >= 60:
        result = "Good Performance! Keep improving your skills for your preferred career."

    else:
        result = "Needs Improvement! Strengthen your basics and practice regularly."
        #Create Performance Chart
    subjects = ["Math", "Science", "English"]
    marks = [Math, Science, English]

    plt.figure(figsize=(6,4))
    plt.bar(subjects, marks)
    plt.title("Student Performance Analysis")
    plt.xlabel("Subjects")
    plt.ylabel("Marks")

    os.makedirs("static", exist_ok=True)
    chart_path = "static/chart.png"

    plt.savefig(chart_path)
    plt.close()
    avg=round(avg,2)
    return render_template(
        "result.html",
        name=name,
        result=result,
        total=total,
        average=avg,
        chart=chart_path
    )

if __name__ == "__main__":
    app.run(debug=True)