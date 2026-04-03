from flask import Flask, request,jsonify

app=Flask(__name__)

class Employee:
    def __init__(self,name="",age=0):
        self.name=name
        self.age=age

    def update_data(self,name,age):
        self.name=name
        self.age=age
        return{
            "message":"Data updated",
            "name" : self.name,
            "age":self.age
            }
    def show_data(self):
        return{
            "name": self.name,
            "age": self.age
            }

emp=Employee()

@app.route("/employee",methods=["GET"])
def employee_api():
    action=request.args.get("action")
    name=request.args.get("name")
    age=request.args.get("age",type=int)

    if action=="update":
        if name is None or age is None:
            return jsonify({"error"})

if __name__=="__main__":
    app.run(debug=True,port=7001)












    

    
