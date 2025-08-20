#!/usr/bin/env python3
"""运行数据库初始化"""

import os
from app.db import init_db

if __name__ == "__main__":
    print("[INFO] Initializing database...")
    # 设置环境变量
    os.environ['MYSQL_HOST'] = '192.168.10.102'
    os.environ['MYSQL_PASSWORD'] = '123456'
    os.environ['MYSQL_DATABASE'] = 'test20250810'
    
    try:
        init_db()
        print("[SUCCESS] Database initialized successfully!")
    except Exception as e:
        print(f"[ERROR] Database initialization failed: {e}")