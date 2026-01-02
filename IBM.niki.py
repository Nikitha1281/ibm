from flask import Flask, jsonify

app = Flask(__name__)

# Function to build a standard JSON response
def build_response(status, data=None):
    return jsonify({
        "status": status,
        "students": data
    })

@app.route("/")
def welcome():
    return "Student API Server is Up and Running"

# Student list data
student_records = [
    {
        "name": "Ravi",
        "department": "CSE",
        "year": 2,
        "email": "ravi@gmail.com"
    },
    {
        "name": "Anita",
        "department": "ECE",
        "year": 3,
        "email": "anita@gmail.com"
    }
]

@app.route("/all_students")
def all_students():
    return build_response("success", student_records)

if __name__ == "__main__":
    app.run(debug=True)
