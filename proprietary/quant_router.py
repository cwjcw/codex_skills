import hashlib
import datetime

class QuantRouter:
    def __init__(self, db_engine):
        self.engine = db_engine
        self.shards = ['AS_5MIN_P1', 'AS_5MIN_P2', 'AS_5MIN_P3']

    def get_shard_for_stock(self, ts_code: str) -> str:
        """保持算法一致，确保新旧股票路由不漂移"""
        hash_val = int(hashlib.md5(ts_code.encode()).hexdigest(), 16)
        index = hash_val % len(self.shards)
        return self.shards[index]

    def check_stock_status(self, ts_code: str):
        """
        从 AS_MASTER 检查股票是否存在及其状态
        """
        sql = f"SELECT name, list_status, list_date, delist_date FROM stock_basic WHERE ts_code = '{ts_code}'"
        res = self.engine.execute_query("AS_MASTER", sql)
        return res[0] if res else None

    def get_kline(self, ts_code: str, freq: str = 'daily'):
        # 1. 先做“体检”：看看这只票到底什么情况
        status_info = self.check_stock_status(ts_code)
        
        if not status_info:
            return f"⚠️ 警告：数据库中未找到股票代码 {ts_code}，请确认是否为新股未同步。"

        # 2. 逻辑判断
        status = status_info['list_status']
        if status == 'D':
            prefix = "【已退市】"
        else:
            prefix = ""

        # 3. 路由逻辑
        if freq == 'daily':
            cluster = "AS_MASTER"
            table = "daily_kline"
        else:
            cluster = self.get_shard_for_stock(ts_code)
            table = "kline_5min"
            
        sql = f"SELECT * FROM {table} WHERE ts_code = '{ts_code}' ORDER BY trade_date DESC LIMIT 100"
        data = self.engine.execute_query(cluster, sql)
        
        return {
            "info": f"{prefix}{status_info['name']} ({ts_code})",
            "status": status,
            "data": data
        }