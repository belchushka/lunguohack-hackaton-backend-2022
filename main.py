import shutil
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///kiter.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Video(db.Model):
    _id = db.Column(db.Integer, primary_key=True)
    link = db.Column(db.Integer)
    language = db.Column(db.String)
    en_translation = db.Column(db.String)
    ru_translation = db.Column(db.String)


def filterFunc(el):
    return el[0] == "v"


# files = os.listdir("rus/rus")
# files = list(filter( filterFunc,files))
# for el in files:
#     src_path = r"rus/rus/"+el
#     to_path = r"static/videos/"+el
#     version = el.replace("v","").replace(".mp4", "")
#     russian_filename = open("rus/rus/"+"r"+version+".txt", "r").read()
#     english_filename = open("rus/rus/"+"e"+version+".txt", "r").read()
#     shutil.move(src_path, to_path)
#     with app.app_context(), app.test_request_context():
#         new_video = Video(link='videos/'+el, language="ru_RU",en_translation=english_filename, ru_translation=russian_filename)
#     db.session.add(new_video)
#     db.session.commit()
#

ma = Marshmallow(app)


class VideoShareSchema(ma.Schema):
    class Meta:
        fields = ('_id', 'link', 'language', 'ru_translation', 'en_translation')


videos_share_schema = VideoShareSchema(many=True)


@app.route("/getVideos", methods=["GET"])
def home():
    videos = Video.query.all()
    return jsonify(videos_share_schema.dump(videos))

@app.route("/checkValidity", methods=["POST"])
def check_validity():
    content = request.json
    # {
    #     "user_string":"string",
    #     "pair_string":"static"
    # }


if __name__ == "__main__":
    app.run(port=8080)
