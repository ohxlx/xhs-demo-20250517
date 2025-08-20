import pymysql


def test_mysql_connection():
    conn = None
    try:
        conn = pymysql.connect(
            host="192.168.10.102",
            user="root",
            password="000000",
            database="test20250810",
            charset="utf8mb4",
            port=3306  # 明确指定端口
        )
        print("MySQL 连接成功！")

        # 测试查询
        with conn.cursor() as cursor:
            cursor.execute("SELECT VERSION()")
            result = cursor.fetchone()
            print(f"MySQL 版本: {result[0]}")

    except pymysql.MySQLError as e:
        print(f"MySQL 连接错误: {e}")
    except Exception as e:
        print(f"其他错误: {e}")
    finally:
        if conn and conn.open:
            conn.close()
            print("连接已关闭")


if __name__ == "__main__":
    test_mysql_connection()