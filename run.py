from app import create_app
from dotenv import load_dotenv, find_dotenv
load_dotenv()  # 默认会在当前工作目录查找 .env

import os
import sys

# 设置编码以处理中文
import locale
try:
    # 尝试设置为UTF-8编码
    locale.setlocale(locale.LC_ALL, 'zh_CN.UTF-8')
except:
    try:
        # Windows下的中文编码
        locale.setlocale(locale.LC_ALL, 'Chinese_China.936')
    except:
        # 如果都失败，使用系统默认
        pass

# 确保标准输出使用UTF-8编码
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

app = create_app()

if __name__ == "__main__":

    load_dotenv(find_dotenv())  # 自动查找并加载项目根目录的 .env
    print("[ENV CHECK] MYSQL_HOST =", os.getenv("MYSQL_HOST"))
    print("[ENV CHECK] MYSQL_DATABASE =", os.getenv("MYSQL_DATABASE"))
    # 生产环境请关掉 debug
    app.run(host="0.0.0.0", port=5000, debug=True)
