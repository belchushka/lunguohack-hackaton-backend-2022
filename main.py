from flask import Flask
import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("mysound-e0296-firebase-adminsdk-mv8il-0d608fbbb2.json")
firebase_admin.initialize_app(cred,{
    "databaseURL":"https://mysound-e0296-default-rtdb.firebaseio.com/"
})

app = Flask(__name__)

ref = db.reference("/")

@app.route("/getVideos", methods=["GET"])
def home():
    res = ref.get()
    return str(res)




if __name__ == "__main__":
    app.run(debug=True)
