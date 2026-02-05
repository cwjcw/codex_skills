import os
import mysql.connector
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class TiDBEngine:
    def __init__(self):
        # 定位项目根目录
        self.base_dir = Path(__file__).resolve().parent.parent
        self.shared_host = os.getenv("TIDB_SHARED_HOST")
        self.shared_port = os.getenv("TIDB_SHARED_PORT")

    def get_connection(self, prefix: str):
        """根据前缀（如 AS_5MIN_P1）获取对应的连接对象"""
        ca_name = os.getenv(f"{prefix}_CA")
        # 证书文件路径：根目录/CA/文件名
        ca_path = self.base_dir / "CA" / ca_name if ca_name else None
        
        config = {
            "host": self.shared_host,
            "port": int(self.shared_port),
            "user": os.getenv(f"{prefix}_USER"),
            "password": os.getenv(f"{prefix}_PWD"),
            "database": os.getenv(f"{prefix}_DBNAME"),
            "ssl_ca": str(ca_path) if ca_path else None,
            "ssl_verify_cert": True
        }
        
        return mysql.connector.connect(**config)

    def execute_query(self, prefix: str, sql: str):
        """执行 SQL 并返回结构化数据"""
        conn = self.get_connection(prefix)
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(sql)
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()