import pymysql
from app.core.config import settings
from urllib.parse import urlparse

# 解析数据库 URL
db_url = settings.DATABASE_URL
# 格式: mysql+pymysql://user:pass@host:port/dbname
if db_url.startswith("mysql+pymysql://"):
    url_part = db_url.replace("mysql+pymysql://", "")
    user_pass, host_db = url_part.split("@")
    user, password = user_pass.split(":")
    host_port, db_name = host_db.split("/")
    if ":" in host_port:
        host, port = host_port.split(":")
        port = int(port)
    else:
        host = host_port
        port = 3306
else:
    print("不支持的数据库连接字符串格式")
    exit(1)

print(f"正在连接数据库: {host}:{port} ({db_name})...")

try:
    connection = pymysql.connect(
        host=host,
        user=user,
        password=password,
        database=db_name,
        port=port,
        cursorclass=pymysql.cursors.DictCursor
    )
    
    print("连接成功！开始修复表结构...")
    
    with connection.cursor() as cursor:
        # 1. 检查 users 表是否存在
        cursor.execute("SHOW TABLES LIKE 'users'")
        if not cursor.fetchone():
            print("users 表不存在，跳过修复（主程序会自动创建）")
        else:
            print("正在检查 users 表缺失字段...")
            
            # 获取现有列
            cursor.execute("DESCRIBE users")
            columns = [row['Field'] for row in cursor.fetchall()]
            
            # 需要添加的字段列表
            fields_to_add = [
                ("role", "VARCHAR(20) DEFAULT 'user'"),
                ("status", "VARCHAR(20) DEFAULT 'active'"),
                ("token_expire", "DATETIME NULL"),
                ("bio", "VARCHAR(500) NULL"),
                ("avatar_url", "VARCHAR(500) NULL"),
                ("email", "VARCHAR(100) NULL")
            ]
            
            for field_name, field_def in fields_to_add:
                if field_name not in columns:
                    print(f"正在添加字段: {field_name}...")
                    try:
                        cursor.execute(f"ALTER TABLE users ADD COLUMN {field_name} {field_def}")
                        print(f"字段 {field_name} 添加成功")
                    except Exception as e:
                        print(f"添加字段 {field_name} 失败: {e}")
                else:
                    print(f"字段 {field_name} 已存在")
                    
        # 2. 检查 videos 表字段长度
        cursor.execute("SHOW TABLES LIKE 'videos'")
        if not cursor.fetchone():
             print("videos 表不存在")
        else:
             print("正在检查 videos 表...")
             try:
                 cursor.execute("ALTER TABLE videos MODIFY COLUMN video_url TEXT")
                 print("video_url 字段已修改为 TEXT")
             except Exception as e:
                 print(f"修改 video_url 失败: {e}")
             
             try:
                 cursor.execute("ALTER TABLE videos MODIFY COLUMN cover_url TEXT")
                 print("cover_url 字段已修改为 TEXT")
             except Exception as e:
                 print(f"修改 cover_url 失败: {e}")

        connection.commit()
        print("数据库修复完成！")

except Exception as e:
    print(f"发生错误: {e}")
finally:
    if 'connection' in locals():
        connection.close()
