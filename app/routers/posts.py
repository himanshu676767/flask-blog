from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import db, Post, User

posts_bp = Blueprint("posts", __name__)

# Create a new post
@posts_bp.route("/", methods=["POST"])
@jwt_required()
def create_post():
    data = request.get_json()
    title = data.get("title")
    content = data.get("content")
    tags = data.get("tags", "")

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    current_user = get_jwt_identity()
    user = User.query.filter_by(username=current_user).first()

    post = Post(title=title, content=content, tags=tags, user_id=user.id)
    db.session.add(post)
    db.session.commit()

    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "tags": post.tags,
        "user_id": post.user_id
    }), 201


# Get all posts
@posts_bp.route("/", methods=["GET"])
def get_all_posts():
    posts = Post.query.all()
    return jsonify([
        {"id": p.id, "title": p.title, "content": p.content, "tags": p.tags, "user_id": p.user_id}
        for p in posts
    ]), 200


# Get a single post by ID
@posts_bp.route("/<int:post_id>", methods=["GET"])
def get_post(post_id):
    post = Post.query.get_or_404(post_id)
    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "tags": post.tags,
        "user_id": post.user_id
    }), 200
