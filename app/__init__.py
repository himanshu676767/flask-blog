# from flask import Flask
# from .config import Config
# from .extensions import db, migrate, bcrypt, jwt
# from .routers import auth, posts, comments, admin
#
# def create_app():
#     app = Flask(__name__)
#     app.config.from_object(Config)
#
#     db.init_app(app)
#     migrate.init_app(app, db)
#     bcrypt.init_app(app)
#     jwt.init_app(app)
#
#     app.register_blueprint(auth.bp)
#     app.register_blueprint(posts.bp)
#     app.register_blueprint(comments.bp)
#     app.register_blueprint(admin.bp)
#
#     return app
from flask import Flask
from app.extensions import db, migrate, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Import and register blueprints
    from app.auth.routes import auth_bp
    from app.routers.posts import posts_bp
    from app.routers.comments import comments_bp
    from app.routers.admin import admin_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(posts_bp, url_prefix="/posts")
    app.register_blueprint(comments_bp, url_prefix="/comments")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    return app
