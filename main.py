from flask import Flask
import pyrebase

firebaseConfig = {
  "apiKey": "AIzaSyDiMTscAw-NO1mxkz00gbgG4agQoaLq438",
  "databaseURL": "https://mysound-e0296-default-rtdb.firebaseio.com/",
  "authDomain": "myproje-eec35.firebaseapp.com",
  "projectId": "myproje-eec35",
  "storageBucket": "myproje-eec35.appspot.com",
  "messagingSenderId": "25179047054",
  "appId": "1:25179047054:web:afd03ead29847260abb5df"
}

app = Flask(__name__)
firebase = pyrebase.initialize_app(firebaseConfig)

@app.route("/getVideos", methods=["GET"])
def home():
    result = firebase.get('/', None)
    print(result)
    return str(result)

@app.route("/checkValidity", methods=["POST"])
def home():
    result = firebase.get('/restaurants', None)
    return str(result)



if __name__ == "__main__":
    app.run(debug=True)
