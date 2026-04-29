from flask import Flask

application = Flask(__name__)


@application.route("/")
def home():
    return "Flask funcionando en Elastic Beanstalk - Johan v2"


@application.route("/health")
def health():
    return {"status": "ok"}
