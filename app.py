from flask import Flask , render_template,request
import csv
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    if request.method =="GET":
        return render_template("index.html")
    
    selected_id = request.form.get("ID")
    id_value =request.form.get("id_value")
    
    if selected_id is None or id_value=="":
        return render_template(
            "error.html",
            message="Wrong Inputs"
        )
        
#----------------BOOK ID-----------#

    if selected_id =="book_id":
        student_data=[]
        total_fine=0
        
        with open("data.csv","r") as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                if row["book_id"] ==id_value:
                    student_data.append(row)
                    
                    total_fine+= int(row["fine"])    
        if len(student_data)==0:
            return render_template(
                "error.html",
                message="No Student Found "
            )

        return render_template(
            "student.html",
            student_data=student_data,
            total_fine=total_fine
        )
#-------------student Id-----------------#
    if selected_id == "student_id":
        days=[]
        
        with open("data.csv", "r") as f:
            reader= csv.DictReader(f)
            
            for row in reader:
                if row["student_id"] == id_value:
                    days.append(int(row["days_issued"]))
        
        
        if len(days)==0:
            return render_template(
                "error.html",
                message="No Book Found"
            )            
        
        No_of_student_issued= len(days)
        average_days_issued = sum(days)/len(days)
        
        
        plt.hist(days)
        
        plt.xlabel("Day")
        plt.ylabel("Frequency")
        plt.title("Days_Issued_distribution")
        
        plt.savefig("static/histogram.png")
        plt.clf()
        
        return render_template(
            "book.html",
            No_of_student_issued = No_of_student_issued,
            average_days_issued=average_days_issued
        )
    return render_template(
        "error.html",
        message="Wrong Inputs"
    )
if __name__=="__main__":
    app.run(debug=True)    
        







        