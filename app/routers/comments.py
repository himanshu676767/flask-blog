from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import db, Comment, Post, User

comments_bp = Blueprint("comments", __name__)

# Add and get comments for a post
@comments_bp.route("/<int:post_id>", methods=["GET", "POST"], endpoint="comments_post")
@jwt_required(optional=True)  # Only POST needs authentication, GET is public
def comments_post(post_id):
    if request.method == "POST":
        # Add comment
        data = request.get_json()
        content = data.get("content")

        if not content:
            return jsonify({"error": "Content is required"}), 400

        current_user = get_jwt_identity()
        if not current_user:
            return jsonify({"error": "Authentication required"}), 401

        user = User.query.filter_by(username=current_user).first()
        post = Post.query.get_or_404(post_id)

        comment = Comment(content=content, post_id=post.id, user_id=user.id)
        db.session.add(comment)
        db.session.commit()

        return jsonify({
            "message": "Comment added successfully",
            "comment": {"id": comment.id, "content": comment.content}
        }), 201

    # GET method → fetch comments
    post = Post.query.get_or_404(post_id)
    comments = [{"id": c.id, "content": c.content, "user_id": c.user_id} for c in post.comments]
    return jsonify(comments), 200


# Delete a comment (owner or admin)
@comments_bp.route("/delete/<int:comment_id>", methods=["DELETE"], endpoint="delete_comment")
@jwt_required()
def delete_comment(comment_id):
    current_user = get_jwt_identity()
    user = User.query.filter_by(username=current_user).first()

    comment = Comment.query.get_or_404(comment_id)

    if comment.user_id != user.id and not user.is_admin:
        return jsonify({"error": "Unauthorized to delete this comment"}), 403

    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted successfully"}), 200
