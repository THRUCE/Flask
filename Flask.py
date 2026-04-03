from flask import Flask, request,jsonify

app=Flask(__name__)

@app.route("/calc",methods=["GET"])
def calculate_sum():
    operation=request.args.get("op")
    a=request.args.get("a",type=float)
    b=request.args.get("b",type=float)
    
    if a is None or b is None:
        return jsonify({"error"})
    
    if operation=="add":
        result = a+b
    elif operation=="sub":
        result = a-b
    elif operation=="mult":
        result = a*b
    elif operation=="div":
        result = a/b
        if b==0:
            return jsonify({"error"})

    return jsonify({
        "operation": operation,
        "a":a,
        "b":b,
        "sum":result
        })


if __name__=="__main__":
    app.run(debug=True,port=7001)
