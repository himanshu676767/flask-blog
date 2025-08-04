from flask import Blueprint, jsonify
from app.extensions import db

from app.models import Post, Comment
from flask_jwt_extended import jwt_required, get_jwt_identity

admin_bp = Blueprint("admin_bp", __name__, url_prefix="/admin")

@admin_bp.route("/", methods=["GET"])
def admin_panel():
    return {"message": "Admin working"}


# Example route: delete a post
@admin_bp.route("/delete/post/<int:post_id>", methods=["DELETE"])
@jwt_required()
def delete_post(post_id):
    # Only admin user check (example: user_id == 1 is admin)
    user_id = get_jwt_identity()
    if user_id != 1:
        return jsonify({"error": "Admin access required"}), 403

    post = Post.query.get(post_id)
    if not post:
        return jsonify({"error": "Post not found"}), 404

    db.session.delete(post)
    db.session.commit()
    return jsonify({"message": "Post deleted successfully"}), 200


# Example route: delete a comment
@admin_bp.route("/delete/comment/<int:comment_id>", methods=["DELETE"])
@jwt_required()
def delete_comment(comment_id):
    user_id = get_jwt_identity()
    if user_id != 1:
        return jsonify({"error": "Admin access required"}), 403

    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted successfully"}), 200
