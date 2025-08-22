import os
import pymysql

def _db_config(db_name=None):
    return {
        "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
        "port": int(os.getenv("MYSQL_PORT", "3306")),
        "user": os.getenv("MYSQL_USER", "root"),
        "password": os.getenv("MYSQL_PASSWORD", ""),
        "database": db_name or os.getenv("MYSQL_DATABASE", "test20250810"),
        "charset": "utf8mb4",
        "autocommit": True,
    }


def get_conn():
    return pymysql.connect(**_db_config())

def init_db():
    create_users = """
    CREATE TABLE IF NOT EXISTS users (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        username VARCHAR(32) NOT NULL,
        nickname VARCHAR(32) DEFAULT NULL,
        phone VARCHAR(20) DEFAULT NULL,
        email VARCHAR(100) DEFAULT NULL,
        gender ENUM('male','female','other') DEFAULT 'other',
        birthday DATE DEFAULT NULL,
        password_hash VARCHAR(255) NOT NULL,
        agree_tos TINYINT(1) NOT NULL DEFAULT 0,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        UNIQUE KEY uk_phone (phone),
        UNIQUE KEY uk_email (email),
        UNIQUE KEY uk_username (username)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    create_posts = """
    CREATE TABLE IF NOT EXISTS posts (
        id BIGINT PRIMARY KEY AUTO_INCREMENT,
        user_id BIGINT NOT NULL,
        content TEXT NOT NULL,
        views_count INT DEFAULT 0,
        comments_count INT DEFAULT 0,
        likes_count INT DEFAULT 0,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        INDEX idx_user_created (user_id, created_at),
        CONSTRAINT fk_posts_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    create_comments = """
        CREATE TABLE IF NOT EXISTS comments (
            id BIGINT PRIMARY KEY AUTO_INCREMENT,
            post_id BIGINT NOT NULL,
            user_id BIGINT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_post_created (post_id, created_at),
            INDEX idx_user_created (user_id, created_at),
            CONSTRAINT fk_comments_post FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
            CONSTRAINT fk_comments_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    create_comment_likes = """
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
    create_follows = """
        CREATE TABLE IF NOT EXISTS follows (
            id BIGINT PRIMARY KEY AUTO_INCREMENT,
            follower_id BIGINT NOT NULL,
            following_id BIGINT NOT NULL,
            created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            UNIQUE KEY uk_follower_following (follower_id, following_id),
            INDEX idx_follower (follower_id),
            INDEX idx_following (following_id),
            CONSTRAINT fk_follows_follower FOREIGN KEY (follower_id) REFERENCES users(id) ON DELETE CASCADE,
            CONSTRAINT fk_follows_following FOREIGN KEY (following_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    create_post_views = """
        CREATE TABLE IF NOT EXISTS post_views (
            id BIGINT PRIMARY KEY AUTO_INCREMENT,
            post_id BIGINT NOT NULL,
            user_id BIGINT NULL,
            ip_address VARCHAR(45),
            viewed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_post_views (post_id),
            INDEX idx_user_views (user_id),
            INDEX idx_post_user_date (post_id, user_id, viewed_at),
            CONSTRAINT fk_post_views_post FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
            CONSTRAINT fk_post_views_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    with get_conn().cursor() as cur:
        cur.execute(create_users)
        cur.execute(create_posts)
        cur.execute(create_comments)
        cur.execute(create_comment_likes)
        cur.execute(create_follows)
        cur.execute(create_post_views)
        
        # 升级现有posts表，添加统计字段（如果不存在）
        try:
            cur.execute("ALTER TABLE posts ADD COLUMN views_count INT DEFAULT 0")
        except:
            pass
        try:
            cur.execute("ALTER TABLE posts ADD COLUMN comments_count INT DEFAULT 0")  
        except:
            pass
        try:
            cur.execute("ALTER TABLE posts ADD COLUMN likes_count INT DEFAULT 0")
        except:
            pass
