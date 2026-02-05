from fastmcp import FastMCP
from universal.db_engine import TiDBEngine

# 1. 初始化
mcp = FastMCP("TidbMasterSystem")
engine = TiDBEngine()

# 2. 注册通用 SQL 执行技能
@mcp.tool()
def query_tidb_cluster(cluster_name: str, sql: str):
    """
    在指定的 TiDB 集群执行原始 SQL 语句。
    
    参数:
    - cluster_name: 可选值为 'AS_MASTER', 'AS_5MIN_P1', 'AS_5MIN_P2', 'AS_5MIN_P3'。
    - sql: 需要执行的 SELECT 查询语句。
    """
    try:
        # 将输入统一转为大写，防止 AI 写错大小写
        prefix = cluster_name.upper().replace("-", "_")
        results = engine.execute_query(prefix, sql)
        return results
    except Exception as e:
        return f"❌ 执行出错：{str(e)}"

# 3. 后续我们会在这里添加专门针对量化分析的 Proprietary Skills
# ...

if __name__ == "__main__":
    mcp.run()