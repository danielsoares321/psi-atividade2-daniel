from flask import Flask
from blueprints.auth import auth_bp
from blueprints.catalog import catalog_bp
from blueprints.reviews import reviews_bp

app.register_blueprint(auth_bp)
app.register_blueprint(catalog_bp)
app.register_blueprint(reviews_bp)

