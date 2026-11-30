
from flask import Flask, request, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello World, welcome to my device lending system"


@app.route("/devices", methods=["GET"])
def get_devices():
    return "Here are all available devices"

@app.route("/render-html")
def render_html():
    name = "Nitin"
    return render_template("index.html",name = name);
@app.route("/add-device", methods=["GET"])
def add_device_page():
    return render_template("add_device.html")


@app.route("/add-device", methods=["POST"])
def post_devices():
    device_name = request.form.get("device_name")
    return f"Device added: {device_name}"

@app.route("/about",methods=["GET","POST"])
def search():
    if request.method == 'POST':
        name = request.form.get("name")
        return render_template("contact.html",name=name)
   


@app.route("/devices/<int:device_id>")
def get_device(device_id):
    return f"device id : {device_id}"



#template inheritance
@app.route("/home")
def homePage():
    return render_template("base.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True,port =5001)
