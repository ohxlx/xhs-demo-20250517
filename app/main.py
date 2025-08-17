from flask import Blueprint, render_template, redirect, url_for, flash, session, request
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
    posts = []
    comments_top_map = {}  # post_id -> [top_comments]
    replies_map = {}       # top_comment_id -> [all descendants (level >=1)]
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            # 1) 取最新 50 条帖子 + 作者（带 user_id）
            cur.execute("""
                SELECT p.id, p.user_id, p.content, p.created_at,
                       u.username, u.nickname
                FROM posts p
                JOIN users u ON u.id = p.user_id
                ORDER BY p.created_at DESC
                LIMIT 50
            """)
            posts = cur.fetchall()

            if not posts:
                return render_template(
                    "feed.html",
                    posts=[],
                    comments_top_map={},
                    replies_map={},
                    is_logged_in=bool(session.get("uid"))
                )

            # 2) 取这些帖子的所有评论（不限制层级）
            post_ids = tuple(p["id"] for p in posts)
            if len(post_ids) == 1:
                in_clause = f"({post_ids[0]})"
            else:
                in_clause = str(post_ids)

            cur.execute(f"""
                SELECT c.id, c.post_id, c.user_id, c.parent_id, c.content, c.created_at,
                       u.username, u.nickname
                FROM comments c
                JOIN users u ON u.id = c.user_id
                WHERE c.post_id IN {in_clause}
                ORDER BY c.created_at ASC
            """)
            all_comments = cur.fetchall()

            # 3) 按 post 分桶，并建立 id -> comment 映射，便于回溯父链
            by_post = {}
            id_map = {}
            for c in all_comments:
                by_post.setdefault(c["post_id"], []).append(c)
                id_map[c["id"]] = c

            # 4) 计算每条评论的 “根评论”（顶层 = 自己；否则顺着 parent_id 找到顶层）
            def find_root_id(cm):
                parent_id = cm["parent_id"]
                if parent_id is None:
                    return cm["id"]
                visited = set()
                cur_node = cm
                while cur_node.get("parent_id") is not None:
                    pid = cur_node["parent_id"]
                    if pid in visited:
                        break
                    visited.add(pid)
                    parent = id_map.get(pid)
                    if not parent or parent["post_id"] != cm["post_id"]:
                        break
                    cur_node = parent
                return cur_node["id"]

            # 5) 构建两张表：
            #    - comments_top_map[post_id] = [顶层评论列表（parent_id is null）]
            #    - replies_map[top_id] = [该顶层下的所有后代（按时间升序）]
            for p in posts:
                pid = p["id"]
                tops = []
                replies_map_for_post = {}  # 临时：top_id -> list
                for c in by_post.get(pid, []):
                    if c["parent_id"] is None:
                        tops.append(c)
                    else:
                        top_id = find_root_id(c)
                        replies_map_for_post.setdefault(top_id, []).append(c)

                # 给所有非顶层评论补上“被回复者昵称/用户名/内容”，便于模板显示
                for lst in replies_map_for_post.values():
                    for cm in lst:
                        parent = id_map.get(cm["parent_id"])
                        if parent:
                            cm["parent_username"] = parent.get("username")
                            cm["parent_nickname"] = parent.get("nickname")
                            cm["parent_content"] = parent.get("content")  # ← 新增：被回复内容
                        else:
                            cm["parent_username"] = None
                            cm["parent_nickname"] = None
                            cm["parent_content"] = None

                # 顶层评论按时间升序
                tops.sort(key=lambda x: x["created_at"])

                comments_top_map[pid] = tops
                for top in tops:
                    tid = top["id"]
                    replies_map[tid] = replies_map_for_post.get(tid, [])

    except Exception as e:
        flash(f"读取广场失败：{e}", "error")

    return render_template(
        "feed.html",
        posts=posts,
        comments_top_map=comments_top_map,
        replies_map=replies_map,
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

# —— 用户公开主页 ——
@bp.route("/user/<int:user_id>", methods=["GET"])
def user_posts(user_id: int):
    profile = None
    posts = []
    post_count = 0
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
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

            cur.execute("SELECT COUNT(*) AS cnt FROM posts WHERE user_id=%s", (user_id,))
            post_count = (cur.fetchone() or {}).get("cnt", 0)

            cur.execute("""
                SELECT id, content, created_at
                FROM posts
                WHERE user_id=%s
                ORDER BY created_at DESC
                LIMIT 100
            """, (user_id,))
            posts = cur.fetchall()
    except Exception as e:
        flash(f"读取用户主页失败：{e}", "error")
        return redirect(url_for("main.feed"))

    display_name = profile["nickname"] or profile["username"]
    avatar_text = (display_name[:2] or "?").upper()

    return render_template(
        "user.html",
        profile=profile,
        posts=posts,
        post_count=post_count,
        display_name=display_name,
        avatar_text=avatar_text,
        current_uid=session.get("uid")
    )

@bp.route("/me", methods=["GET"])
@login_required
def me():
    display = session.get("nickname") or session.get("username")
    posts = []
    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            cur.execute("""
                SELECT id, content, created_at
                FROM posts
                WHERE user_id=%s
                ORDER BY created_at DESC
                LIMIT 100
            """, (session.get("uid"),))
            posts = cur.fetchall()
    except Exception as e:
        flash(f"读取帖子失败：{e}", "error")

    return render_template(
        "me.html",
        display_name=display,
        username=session.get("username"),
        nickname=session.get("nickname"),
        posts=posts,
        uid=session.get("uid")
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
