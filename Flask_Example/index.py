from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    user = "John Doe"
    return render_template("index.html", username=user)
    #return "Hello from Flask!"

@app.route("/index")
def index_page():
    user = "John Doe"
    return render_template("index.html", username=user)

class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"Name: {self.name}\nPhone: {self.phone}"




@app.route("/about")
def about():

    contacts = [
        Contact("Joe CEO", "(206) 342-8631"),
        Contact("Jack HR", "(717) 550-1675"),
        Contact("Bob Manager", "(253) 644-2182"),
        Contact("Mike", "(262) 162-15851"),
        Contact("Steve", "(201) 874-8593"),
    ]
    return render_template("about.html", contacts=contacts)

if __name__ == "__main__":
    app.run(debug=True, port=8000)

   
