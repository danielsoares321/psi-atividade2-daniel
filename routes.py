from flask import request, redirect, url_for, session
import models
from blueprints.reviews import reviews_bp


@reviews_bp.route("/livro/<int:livro_id>/resenhar", methods=["POST"])
def resenhar(livro_id):