import re
import time
import unittest
from datetime import date, timedelta

from utils.log import MyLog
from utils.wrappers import *
from api.shop import Shop
from common.tools import Tools
from common.datafactory import DataFactory


class NormalRenewal(unittest.TestCase):

    def setUp(self):
        """
        测试前的准备工作
        """
        self.log = MyLog.get_log()
        self.logger = self.log.get_logger()
        self.shop = Shop()
        self.tools = Tools()
        self.df = DataFactory()

    @retry()
    @delay()
    def test_normal_renewal_month(self):
        """
        case描述:月付商品-正常续租
        step 1:商城-下单
        step 2:商城订单审核
        step 3:商城订单发货并收货
        step 4:月付商品-正常续租
        """
        self.start_time = time.time()

        # step 1：商城-下单
        order_sn = self.df.create_order_sn_month()
        self.assertIsNotNone(order_sn)  # 断言返回值不为空
        print("商城下单成功", order_sn)

        # step 2:商城订单审核
        # order_sn = "2025032720118047006"
        time.sleep(10)
        res = self.df.shop_order_examine(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("商城订单审核成功", res)

        # step 3:商城订单发货并收货
        # time.sleep(5)
        res = self.df.shop_order_deliver(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("商城订单发货并收货成功", res)

        # step 4:月付商品-正常续租
        # 修改订单表
        from utils.config_db import MySQLDatabase
        sql = f"UPDATE db_order.t_orders SET real_start_date = '{(date.today()+timedelta(days=2)).strftime('%Y%m%d')}' where order_id = '{order_sn}';"
        db = MySQLDatabase()
        db.execute_sql(db_name="db_order", sql=sql)

        # 修改账单起租日
        res = self.shop.modify_order_start_date(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("修改账单起租日成功", res.json())

        # 执行定时任务
        res = self.shop.execute_scheduled_task(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("月付商品正常续租成功", res.json())


    def tearDown(self):
        """
        测试后的清理工作
        """
        pass

if __name__ == "__main__":
    unittest.main()

