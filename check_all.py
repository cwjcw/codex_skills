from universal.db_engine import TiDBEngine

engine = TiDBEngine()
clusters = ['AS_MASTER', 'AS_5MIN_P1', 'AS_5MIN_P2', 'AS_5MIN_P3']

for c in clusters:
    try:
        res = engine.execute_query(c, "SELECT 1 as connected;")
        print(f"✅ 集群 {c}: 连接成功!")
    except Exception as e:
        print(f"❌ 集群 {c}: 连接失败! 错误: {e}")