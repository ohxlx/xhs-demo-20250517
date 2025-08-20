#!/usr/bin/env python3
"""创建点赞表的脚本"""

import os
import pymysql

# 从环境变量或直接设置数据库配置
MYSQL_HOST = os.environ.get('MYSQL_HOST', '192.168.10.102')
MYSQL_USER = os.environ.get('MYSQL_USER', 'root')
MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', '123456')
MYSQL_DATABASE = os.environ.get('MYSQL_DATABASE', 'test20250810')

def create_likes_table():
    """创建评论点赞表"""
    try:
        # 连接数据库
        connection = pymysql.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE,
            charset='utf8mb4'
        )
        
        with connection.cursor() as cursor:
            # 创建评论点赞表
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS comment_likes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                comment_id INT NOT NULL,
                user_id INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE KEY unique_comment_user (comment_id, user_id),
                FOREIGN KEY (comment_id) REFERENCES comments(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
            """
            
            cursor.execute(create_table_sql)
            connection.commit()
            print("[SUCCESS] comment_likes table created successfully!")
            
            # 检查表是否存在
            cursor.execute("SHOW TABLES LIKE 'comment_likes'")
            result = cursor.fetchone()
            if result:
                print("[SUCCESS] Table exists, structure validated")
                
                # 显示表结构
                cursor.execute("DESCRIBE comment_likes")
                columns = cursor.fetchall()
                print("\nTable structure:")
                for column in columns:
                    print(f"  {column[0]}: {column[1]} {column[3] or ''} {column[5] or ''}")
            else:
                print("[ERROR] Table creation failed")
                
    except Exception as e:
        print(f"[ERROR] Creating table error: {e}")
    finally:
        if 'connection' in locals():
            connection.close()

if __name__ == "__main__":
    print(f"[INFO] Connecting to database: {MYSQL_HOST}/{MYSQL_DATABASE}")
    create_likes_table()