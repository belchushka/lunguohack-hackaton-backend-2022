import shutil
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from polyfuzz import PolyFuzz
from polyfuzz.models import Embeddings
from flair.embeddings import TransformerWordEmbeddings
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///kiter.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

def get_difference(s1, s2):
    from_list = [s1]
    to_list = [s2]

    embeddings = TransformerWordEmbeddings('bert-base-multilingual-cased')
    bert = Embeddings(embeddings)
    model = PolyFuzz(bert)
    model.match(from_list, to_list)

    return list(model.match(from_list, to_list).get_matches()["Similarity"])[0]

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
    simularity = get_difference(content['user_string'], content['pair_string'])
    return jsonify({
        "simularity":simularity,
        "pair_string":content['pair_string']
    })



if __name__ == "__main__":
    app.run(host="10.17.64.60", port=8000)
