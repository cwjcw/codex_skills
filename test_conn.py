import os
from pathlib import Path
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_db_config(prefix: str):
    """
    根据前缀（如 AS_MASTER）自动组装配置字典
    """
    base_dir = Path(__file__).parent
    ca_name = os.getenv(f"{prefix}_CA")
    
    return {
        "host": os.getenv("TIDB_SHARED_HOST"),
        "port": int(os.getenv("TIDB_SHARED_PORT")),
        "user": os.getenv(f"{prefix}_USER"),
        "password": os.getenv(f"{prefix}_PWD"),
        "database": os.getenv(f"{prefix}_DBNAME"),
        "ssl_ca": str(base_dir / "CA" / ca_name) if ca_name else None,
        "ssl_verify_cert": True
    }

def connect_to_cluster(cluster_alias: str):
    config = get_db_config(cluster_alias)
    print(f"🚀 正在连接到集群: {cluster_alias}...")
    try:
        conn = mysql.connector.connect(**config)
        return conn
    except Exception as e:
        print(f"❌ 连接 {cluster_alias} 失败: {e}")
        return None

# 测试一下
if __name__ == "__main__":
    master_conn = connect_to_cluster("AS_MASTER")
    if master_conn:
        print("✅ 主库连通了！")
        master_conn.close()