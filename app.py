from flask import Flask,render_template,request
app = Flask(__name__)
#Home page Route
@app.route("/")
def home():
    return render_template("index.html")
#AI Prediction Route
@app.route("/predict",methods=["POST"])
def predict():
      name=request.form["name"]
      Math=int(request.form["Math"])
      Science=int(request.form["Science"])
      English=int(request.form["English"])
      intrest=int(request.form["intrest"])
  #Total&Average Calculation
      total=Math+Science+English
      avg= total/3

  #Simple AI Logic(rule based)
      if avg>=80:
         result="Excellent Performance-Future: Software Engineer/AI Engineer"
      elif avg >=60:
         result="Good Performance-Future: Web Developer/Data Analyst"
      else:
        result="Needs Improvement-focus on Basics& Practice"
        return render_template ("result.html",name=name,result=result)
  
  

if __name__=="__main__":
   app.run(debug=True)
   
