from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import pymysql
import re
from datetime import datetime
from .db import get_conn

bp = Blueprint("auth", __name__)

def valid_email(email: str) -> bool:
    return re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", email or "") is not None

def valid_phone(phone: str) -> bool:
    return re.match(r"^[0-9+\-\s]{6,20}$", phone or "") is not None

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html", now=datetime.now().date().isoformat())

    # POST
    f = request.form
    username = (f.get("username") or "").strip()
    nickname = (f.get("nickname") or "").strip() or None
    gender = f.get("gender") or "other"
    birthday = (f.get("birthday") or "").strip() or None
    password = f.get("password") or ""
    confirm = f.get("confirm") or ""
    
    # 检查是否为AJAX请求（支持小红书风格提示）
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'

    # 校验
    if not username:
        error_msg = "请输入用户名"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.register"))
    if len(username) > 32:
        error_msg = "用户名过长，最多32个字符"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.register"))
    if not nickname:
        error_msg = "请输入昵称"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.register"))
    if password != confirm:
        error_msg = "两次输入的密码不一致"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.register"))
    if len(password) < 6:
        error_msg = "密码至少需要6位字符"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.register"))
    if birthday:
        try:
            datetime.strptime(birthday, "%Y-%m-%d")
        except ValueError:
            error_msg = "生日日期格式不正确"
            if is_ajax: return jsonify({"success": False, "message": error_msg})
            flash(error_msg, "error"); return redirect(url_for("auth.register"))

    pwd_hash = generate_password_hash(password)

    try:
        with get_conn().cursor() as cur:
            cur.execute("""
                INSERT INTO users (username, nickname, gender, birthday, password_hash, agree_tos)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (username, nickname, gender, birthday, pwd_hash, 1))
        success_msg = "注册成功！欢迎加入小红书～"
        if is_ajax: 
            return jsonify({"success": True, "message": success_msg, "redirect": url_for("auth.login")})
        flash(success_msg, "success")
        return redirect(url_for("auth.login"))
    except pymysql.err.IntegrityError as e:
        msg = str(e)
        if "uk_username" in msg:
            error_msg = "这个用户名已经被占用了，换一个试试～"
        else:
            error_msg = "用户名可能已存在，请换一个试试"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error")
        return redirect(url_for("auth.register"))
    except Exception as e:
        error_msg = f"注册失败，请稍后重试"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error")
        return redirect(url_for("auth.register"))

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    identifier = (request.form.get("identifier") or "").strip()
    password = request.form.get("password") or ""
    
    # 检查是否为AJAX请求（支持小红书风格提示）
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
    
    if not identifier or not password:
        error_msg = "请输入用户名和密码"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.login"))

    try:
        with get_conn().cursor(pymysql.cursors.DictCursor) as cur:
            cur.execute("""
                SELECT id, username, nickname, gender, birthday, password_hash, created_at
                FROM users
                WHERE username=%s
                LIMIT 1
            """, (identifier,))
            row = cur.fetchone()
    except Exception as e:
        error_msg = "登录失败，请稍后重试"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error")
        return redirect(url_for("auth.login"))

    if not row:
        error_msg = "用户名不存在，请检查后重试"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.login"))
    if not check_password_hash(row["password_hash"], password):
        error_msg = "密码不正确，请重新输入"
        if is_ajax: return jsonify({"success": False, "message": error_msg})
        flash(error_msg, "error"); return redirect(url_for("auth.login"))

    # 登录成功
    session["uid"] = row["id"]
    session["username"] = row["username"]
    session["nickname"] = row["nickname"]
    session["gender"] = row["gender"]
    session["birthday"] = row["birthday"]
    
    success_msg = "登录成功，欢迎回来～"
    next_url = request.args.get("next") or url_for("main.me")
    
    if is_ajax: 
        return jsonify({"success": True, "message": success_msg, "redirect": next_url})
    flash(success_msg, "success")
    return redirect(next_url)

@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("已退出登录，期待下次再见～", "success")
    return redirect(url_for("auth.login"))
