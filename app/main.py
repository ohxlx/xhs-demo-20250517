from flask import Blueprint, render_template, redirect, url_for, flash, session, request, jsonify
from functools import wraps
import pymysql
from .db import get_conn
import hashlib
import colorsys

bp = Blueprint("main", __name__)

# =========================
# 颜色：昵称稳定的小清新配色
# =========================
def _hash01(name: str) -> float:
    """将昵称哈希为 0~1 的浮点数（稳定色相）"""
    name = (name or "").strip()
    if not name:
        return 0.0
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF

def _pastel_fg(name: str) -> str:
    """
    前景色（文字/描边）：稍深，保证在浅背景上有对比度
    使用 HLS：h=hash, l=0.32, s=0.50
    """
    h = _hash01(name)
    r, g, b = colorsys.hls_to_rgb(h, 0.32, 0.50)
    return f"rgb({int(r*255)}, {int(g*255)}, {int(b*255)})"

def _pastel_bg(name: str) -> str:
    """
    背景浅色：小清新风格
    使用 HLS：h=hash, l=0.88, s=0.38（亮度高、饱和度适中）
    """
    h = _hash01(name)
    r, g, b = colorsys.hls_to_rgb(h, 0.88, 0.38)
    return f"rgb({int(r*255)}, {int(g*255)}, {int(b*255)})"

@bp.app_context_processor
def inject_color_utils():
    # 模板里用 name_color(昵称) 作为文字/边框色，用 name_tint(昵称) 作为浅背景色
    return dict(
        name_color=_pastel_fg,
        name_tint=_pastel_bg,
    )

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("uid"):
            flash("请先登录。", "error")
            return redirect(url_for("auth.login", next=request.path))
        return view(*args, **kwargs)
    return wrapped

@bp.route("/", methods=["GET"])
def home():
    # 直接进广场
    return redirect(url_for("main.feed"))

# —— 广场（所有人的帖子）——
@bp.route("/feed", methods=["GET"])
def feed():
    page = int(request.args.get('page', 1))
    per_page = 10  # 每页显示10条帖子
    offset = (page - 1) * per_page
    
    posts = []
    total_posts = 0
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 1) 获取总帖子数
            cur.execute("SELECT COUNT(*) as total FROM posts")
            total_posts = cur.fetchone()['total']
            
            # 2) 分页获取帖子 + 作者
            cur.execute("""
                SELECT p.id, p.user_id, p.content, p.created_at,
                       u.username, u.nickname
                FROM posts p
                JOIN users u ON u.id = p.user_id
                ORDER BY p.created_at DESC
                LIMIT %s OFFSET %s
            """, (per_page, offset))
            posts = cur.fetchall()

            if not posts:
                total_pages = 0
                return render_template(
                    "feed.html",
                    posts=[],
                    current_page=page,
                    total_pages=total_pages,
                    has_prev=False,
                    has_next=False,
                    prev_page=None,
                    next_page=None,
                    is_logged_in=bool(session.get("uid"))
                )

            # 3) 只加载每个帖子的前3条顶层评论（性能优化）
            comments_summary = {}  # post_id -> {'comments': [comments], 'total': count}
            post_ids = tuple(p["id"] for p in posts)
            
            for post in posts:
                post_id = post["id"]
                
                # 获取该帖子的评论统计
                cur.execute("""
                    SELECT COUNT(*) as total_comments
                    FROM comments 
                    WHERE post_id = %s AND parent_id IS NULL
                """, (post_id,))
                total_comments = cur.fetchone()['total_comments']
                
                # 只获取前3条顶层评论及其基本回复
                cur.execute("""
                    SELECT c.id, c.post_id, c.user_id, c.parent_id, c.content, c.created_at,
                           u.username, u.nickname,
                           COALESCE(like_counts.count, 0) as like_count,
                           CASE WHEN user_likes.comment_id IS NOT NULL THEN 1 ELSE 0 END as user_liked
                    FROM comments c
                    JOIN users u ON u.id = c.user_id
                    LEFT JOIN (
                        SELECT comment_id, COUNT(*) as count 
                        FROM comment_likes 
                        GROUP BY comment_id
                    ) like_counts ON like_counts.comment_id = c.id
                    LEFT JOIN comment_likes user_likes ON user_likes.comment_id = c.id AND user_likes.user_id = %s
                    WHERE c.post_id = %s AND c.parent_id IS NULL
                    ORDER BY c.created_at ASC
                    LIMIT 3
                """, (session.get("uid") or 0, post_id))
                top_comments = cur.fetchall()
                
                # 为每个顶层评论获取前2条回复
                for comment in top_comments:
                    cur.execute("""
                        SELECT r.id, r.post_id, r.user_id, r.parent_id, r.content, r.created_at,
                               u.username, u.nickname,
                               pc.username as parent_username, pc.nickname as parent_nickname
                        FROM comments r
                        JOIN users u ON u.id = r.user_id
                        LEFT JOIN comments p ON p.id = r.parent_id
                        LEFT JOIN users pc ON pc.id = p.user_id
                        WHERE r.post_id = %s AND (r.parent_id = %s OR r.parent_id IN (
                            SELECT id FROM comments WHERE parent_id = %s
                        ))
                        ORDER BY r.created_at ASC
                        LIMIT 2
                    """, (post_id, comment['id'], comment['id']))
                    comment['replies'] = cur.fetchall()
                
                comments_summary[post_id] = {
                    'comments': top_comments,
                    'total': total_comments
                }

            # 4) 计算分页信息
            total_pages = (total_posts + per_page - 1) // per_page
            has_prev = page > 1
            has_next = page < total_pages
            prev_page = page - 1 if has_prev else None
            next_page = page + 1 if has_next else None

    except Exception as e:
        flash(f"读取广场失败：{e}", "error")
        comments_summary = {}
        total_pages = 0
        has_prev = False
        has_next = False
        prev_page = None
        next_page = None

    return render_template(
        "feed.html",
        posts=posts,
        comments_summary=comments_summary,
        current_page=page,
        total_pages=total_pages,
        has_prev=has_prev,
        has_next=has_next,
        prev_page=prev_page,
        next_page=next_page,
        is_logged_in=bool(session.get("uid"))
    )

# —— 发表评论（需登录）——
@bp.route("/comment/<int:post_id>", methods=["POST"])
@login_required
def comment(post_id: int):
    content = (request.form.get("content") or "").strip()
    parent_id_raw = (request.form.get("reply_to") or "").strip()
    parent_id = int(parent_id_raw) if parent_id_raw.isdigit() else None

    if not content:
        flash("评论不能为空。", "error")
        return redirect(url_for("main.feed") + f"#post-{post_id}")
    if len(content) > 1000:
        flash("评论过长（最多1000字）。", "error")
        return redirect(url_for("main.feed") + f"#post-{post_id}")

    # 小红书风格：清理掉用户输入中的@前缀，让前端统一处理显示
    # 移除开头的@用户名格式，存储纯净的回复内容
    import re
    content = re.sub(r'^@[^\s]+\s*[：:]\s*', '', content)
    content = re.sub(r'^@[^\s]+\s+', '', content)
    content = content.strip()

    if not content:
        flash("评论内容不能为空。", "error")
        return redirect(url_for("main.feed") + f"#post-{post_id}")

    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            if parent_id:
                cur.execute("SELECT id, post_id FROM comments WHERE id=%s LIMIT 1", (parent_id,))
                parent_row = cur.fetchone()
                if not parent_row or int(parent_row["post_id"]) != int(post_id):
                    flash("要回复的评论不存在或不属于该帖子。", "error")
                    return redirect(url_for("main.feed") + f"#post-{post_id}")

            cur.execute(
                "INSERT INTO comments (post_id, user_id, parent_id, content) VALUES (%s,%s,%s,%s)",
                (post_id, session["uid"], parent_id, content)
            )
        flash("评论已发布。", "success")
    except Exception as e:
        flash(f"发布评论失败：{e}", "error")
    return redirect(url_for("main.feed") + f"#post-{post_id}")

# —— 用户主页 ——
@bp.route("/profile/<int:user_id>", methods=["GET"])
def user_profile(user_id: int):
    """查看其他用户的主页"""
    profile = None
    posts = []
    total_likes = 0
    page = int(request.args.get('page', 1))
    per_page = 20
    offset = (page - 1) * per_page
    total_posts = 0
    
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 获取用户信息
            cur.execute("""
                SELECT id, username, nickname, created_at
                FROM users
                WHERE id=%s
                LIMIT 1
            """, (user_id,))
            profile = cur.fetchone()
            if not profile:
                flash("该用户不存在。", "error")
                return redirect(url_for("main.feed"))

            # 获取总帖子数
            cur.execute("SELECT COUNT(*) as total FROM posts WHERE user_id=%s", (user_id,))
            total_posts = cur.fetchone()['total']

            # 分页获取用户帖子
            cur.execute("""
                SELECT id, content, created_at
                FROM posts
                WHERE user_id=%s
                ORDER BY created_at DESC
                LIMIT %s OFFSET %s
            """, (user_id, per_page, offset))
            posts = cur.fetchall()
            
            # 获取用户所有评论的获赞总数
            cur.execute("""
                SELECT COUNT(*) as total_likes
                FROM comment_likes cl
                JOIN comments c ON c.id = cl.comment_id
                WHERE c.user_id = %s
            """, (user_id,))
            result = cur.fetchone()
            total_likes = result["total_likes"] if result else 0
            
        # 计算分页信息
        total_pages = (total_posts + per_page - 1) // per_page if total_posts > 0 else 1
        has_prev = page > 1
        has_next = page < total_pages
        prev_page = page - 1 if has_prev else None
        next_page = page + 1 if has_next else None
            
    except Exception as e:
        flash(f"读取用户主页失败：{e}", "error")
        return redirect(url_for("main.feed"))

    display_name = profile["nickname"] or profile["username"]

    return render_template(
        "profile.html",
        display_name=display_name,
        username=profile["username"],
        nickname=profile["nickname"],
        posts=posts,
        total_likes=total_likes,
        profile_user_id=user_id,
        current_page=page,
        total_pages=total_pages,
        has_prev=has_prev,
        has_next=has_next,
        prev_page=prev_page,
        next_page=next_page
    )

@bp.route("/me", methods=["GET"])
@login_required
def me():
    display = session.get("nickname") or session.get("username")
    page = int(request.args.get('page', 1))
    per_page = 20  # 我的页面显示更多
    offset = (page - 1) * per_page
    
    posts = []
    total_likes = 0
    total_posts = 0
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 获取总帖子数
            cur.execute("SELECT COUNT(*) as total FROM posts WHERE user_id=%s", (session.get("uid"),))
            total_posts = cur.fetchone()['total']
            
            # 分页获取用户帖子
            cur.execute("""
                SELECT id, content, created_at
                FROM posts
                WHERE user_id=%s
                ORDER BY created_at DESC
                LIMIT %s OFFSET %s
            """, (session.get("uid"), per_page, offset))
            posts = cur.fetchall()
            
            # 获取用户所有评论的获赞总数
            cur.execute("""
                SELECT COUNT(*) as total_likes
                FROM comment_likes cl
                JOIN comments c ON c.id = cl.comment_id
                WHERE c.user_id = %s
            """, (session.get("uid"),))
            result = cur.fetchone()
            total_likes = result["total_likes"] if result else 0
            
        # 计算分页信息
        total_pages = (total_posts + per_page - 1) // per_page if total_posts > 0 else 1
        has_prev = page > 1
        has_next = page < total_pages
        prev_page = page - 1 if has_prev else None
        next_page = page + 1 if has_next else None
            
    except Exception as e:
        flash(f"读取数据失败：{e}", "error")
        total_pages = 1
        has_prev = False
        has_next = False
        prev_page = None
        next_page = None

    return render_template(
        "me.html",
        display_name=display,
        username=session.get("username"),
        nickname=session.get("nickname"),
        posts=posts,
        total_likes=total_likes,
        uid=session.get("uid"),
        current_page=page,
        total_pages=total_pages,
        has_prev=has_prev,
        has_next=has_next,
        prev_page=prev_page,
        next_page=next_page
    )

@bp.route("/post", methods=["POST"])
@login_required
def create_post():
    content = (request.form.get("content") or "").strip()
    if not content:
        flash("内容不能为空。", "error")
        return redirect(url_for("main.me"))
    if len(content) > 2000:
        flash("内容过长（最多2000字）。", "error")
        return redirect(url_for("main.me"))

    try:
        with get_conn().cursor() as cur:
            cur.execute("INSERT INTO posts (user_id, content) VALUES (%s,%s)", (session["uid"], content))
        flash("发布成功！", "success")
    except Exception as e:
        flash(f"发布失败：{e}", "error")
    return redirect(url_for("main.me"))

@bp.route("/post/<int:post_id>/delete", methods=["POST"])
@login_required
def delete_post(post_id: int):
    try:
        with get_conn().cursor() as cur:
            cur.execute("DELETE FROM posts WHERE id=%s AND user_id=%s", (post_id, session["uid"]))
            if cur.rowcount:
                flash("已删除。", "success")
            else:
                flash("删除失败：不存在或无权限。", "error")
    except Exception as e:
        flash(f"删除失败：{e}", "error")
    return redirect(url_for("main.me"))

# —— API接口：按需加载评论 ——
@bp.route("/api/comments/<int:post_id>", methods=["GET"])
def api_load_comments(post_id: int):
    """加载指定帖子的更多评论"""
    page = int(request.args.get('page', 1))
    per_page = 10
    offset = (page - 1) * per_page
    
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 获取评论总数
            cur.execute("""
                SELECT COUNT(*) as total
                FROM comments 
                WHERE post_id = %s AND parent_id IS NULL
            """, (post_id,))
            total_comments = cur.fetchone()['total']
            
            # 获取分页评论
            cur.execute("""
                SELECT c.id, c.post_id, c.user_id, c.parent_id, c.content, c.created_at,
                       u.username, u.nickname,
                       COALESCE(like_counts.count, 0) as like_count,
                       CASE WHEN user_likes.comment_id IS NOT NULL THEN 1 ELSE 0 END as user_liked
                FROM comments c
                JOIN users u ON u.id = c.user_id
                LEFT JOIN (
                    SELECT comment_id, COUNT(*) as count 
                    FROM comment_likes 
                    GROUP BY comment_id
                ) like_counts ON like_counts.comment_id = c.id
                LEFT JOIN comment_likes user_likes ON user_likes.comment_id = c.id AND user_likes.user_id = %s
                WHERE c.post_id = %s AND c.parent_id IS NULL
                ORDER BY c.created_at ASC
                LIMIT %s OFFSET %s
            """, (session.get("uid") or 0, post_id, per_page, offset))
            comments = cur.fetchall()
            
            # 为每个评论加载回复
            for comment in comments:
                cur.execute("""
                    SELECT r.id, r.post_id, r.user_id, r.parent_id, r.content, r.created_at,
                           u.username, u.nickname,
                           pc.username as parent_username, pc.nickname as parent_nickname
                    FROM comments r
                    JOIN users u ON u.id = r.user_id
                    LEFT JOIN comments p ON p.id = r.parent_id
                    LEFT JOIN users pc ON pc.id = p.user_id
                    WHERE r.post_id = %s AND r.parent_id = %s
                    ORDER BY r.created_at ASC
                    LIMIT 5
                """, (post_id, comment['id']))
                comment['replies'] = cur.fetchall()
            
            total_pages = (total_comments + per_page - 1) // per_page
            has_more = page < total_pages
            
            return jsonify({
                "success": True,
                "comments": comments,
                "has_more": has_more,
                "total": total_comments,
                "page": page
            })
            
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@bp.route("/api/replies/<int:comment_id>", methods=["GET"])
def api_load_replies(comment_id: int):
    """加载指定评论的更多回复"""
    page = int(request.args.get('page', 1))
    per_page = 10
    offset = (page - 1) * per_page
    
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 获取回复总数
            cur.execute("""
                SELECT COUNT(*) as total
                FROM comments 
                WHERE parent_id = %s
            """, (comment_id,))
            total_replies = cur.fetchone()['total']
            
            # 获取分页回复
            cur.execute("""
                SELECT r.id, r.post_id, r.user_id, r.parent_id, r.content, r.created_at,
                       u.username, u.nickname,
                       pc.username as parent_username, pc.nickname as parent_nickname
                FROM comments r
                JOIN users u ON u.id = r.user_id
                LEFT JOIN comments p ON p.id = r.parent_id
                LEFT JOIN users pc ON pc.id = p.user_id
                WHERE r.parent_id = %s
                ORDER BY r.created_at ASC
                LIMIT %s OFFSET %s
            """, (comment_id, per_page, offset))
            replies = cur.fetchall()
            
            total_pages = (total_replies + per_page - 1) // per_page
            has_more = page < total_pages
            
            return jsonify({
                "success": True,
                "replies": replies,
                "has_more": has_more,
                "total": total_replies,
                "page": page
            })
            
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

# —— 点赞功能 ——
@bp.route("/like/<int:comment_id>", methods=["POST"])
@login_required
def like_comment(comment_id: int):
    """切换评论的点赞状态"""
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 检查评论是否存在
            cur.execute("SELECT id, post_id FROM comments WHERE id=%s", (comment_id,))
            comment = cur.fetchone()
            if not comment:
                return {"success": False, "message": "评论不存在"}, 404
            
            # 检查用户是否已经点赞
            cur.execute("SELECT id FROM comment_likes WHERE comment_id=%s AND user_id=%s", 
                       (comment_id, session["uid"]))
            existing_like = cur.fetchone()
            
            if existing_like:
                # 取消点赞
                cur.execute("DELETE FROM comment_likes WHERE comment_id=%s AND user_id=%s", 
                           (comment_id, session["uid"]))
                liked = False
            else:
                # 添加点赞
                cur.execute("INSERT INTO comment_likes (comment_id, user_id) VALUES (%s, %s)", 
                           (comment_id, session["uid"]))
                liked = True
            
            # 获取新的点赞数
            cur.execute("SELECT COUNT(*) as count FROM comment_likes WHERE comment_id=%s", (comment_id,))
            like_count = cur.fetchone()["count"]
            
            return jsonify({"success": True, "liked": liked, "count": like_count})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

# —— 管理功能 ——
@bp.route("/admin/init-likes-table", methods=["GET"])
def init_likes_table():
    """初始化点赞表（临时管理接口）"""
    try:
        from .db import get_conn
        with get_conn().cursor() as cur:
            create_sql = """
            CREATE TABLE IF NOT EXISTS comment_likes (
                id BIGINT PRIMARY KEY AUTO_INCREMENT,
                comment_id BIGINT NOT NULL,
                user_id BIGINT NOT NULL,
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE KEY uk_comment_user (comment_id, user_id),
                INDEX idx_comment_likes (comment_id),
                INDEX idx_user_likes (user_id),
                CONSTRAINT fk_comment_likes_comment FOREIGN KEY (comment_id) REFERENCES comments(id) ON DELETE CASCADE,
                CONSTRAINT fk_comment_likes_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
            """
            cur.execute(create_sql)
            return jsonify({"success": True, "message": "comment_likes table created successfully"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@bp.route("/admin/optimize-db", methods=["GET"])
def optimize_database():
    """数据库性能优化（添加必要索引）"""
    try:
        from .db import get_conn
        with get_conn().cursor() as cur:
            # 为帖子表添加索引
            cur.execute("CREATE INDEX IF NOT EXISTS idx_posts_created_at ON posts(created_at DESC)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_posts_user_created ON posts(user_id, created_at DESC)")
            
            # 为评论表添加索引
            cur.execute("CREATE INDEX IF NOT EXISTS idx_comments_post_parent ON comments(post_id, parent_id)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_comments_parent_created ON comments(parent_id, created_at)")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_comments_user_created ON comments(user_id, created_at DESC)")
            
            # 为用户表添加索引（如果需要）
            cur.execute("CREATE INDEX IF NOT EXISTS idx_users_username ON users(username)")
            
            return jsonify({"success": True, "message": "数据库索引优化完成"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500
