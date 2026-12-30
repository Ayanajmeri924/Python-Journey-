'''
1. What is Flask?
Flask is a lightweight Python web framework used to build web applications and APIs.

In simple words, suppose you want to build:
- A website with a login page.
- A REST API for a project.
- A backend that communicates with a database.
- A server that receives requests and sends responses.
Flask helps you build the backend for these applications.

Think of it like this:
Java    ---> Python
Spring Boot    	--->   Flask
"@GetMapping(""/"")"   ---> "@app.route(""/"")"
Controller method    ---> Route function
SpringApplication.run()     ---> app.run()

'''

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to my website!"

@app.route("/about")
def about():
    return "This is my About page!"

app.run(debug=True)