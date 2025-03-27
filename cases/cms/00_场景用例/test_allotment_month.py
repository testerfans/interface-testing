import re
import time
import unittest
from utils.log import MyLog
from utils.wrappers import *
from api.shop import Shop
from common.tools import Tools
from common.datafactory import DataFactory


class AllotmentMonth(unittest.TestCase):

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
    def test_allotment_month(self):
        """
        case描述:月付商品-调拨
        step 1:商城-下单
        step 2:商城订单审核
        step 3:商城订单发货并收货
        step 4:月付商品-调拨
        """
        self.start_time = time.time()

        # step 1：商城-下单
        order_sn = self.df.create_order_sn_month()
        self.assertIsNotNone(order_sn)  # 断言返回值不为空
        print("商城下单成功", order_sn)

        # step 2:商城订单审核
        time.sleep(10)
        res = self.df.shop_order_examine(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("商城订单审核成功")

        # step 3:商城订单发货并收货
        res = self.df.shop_order_deliver(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("商城订单发货并收货成功")

        # step 4:月付商品-调拨
        # 获取订单信息（sn）
        res = self.shop.query_device_list(order_sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        sn = res.json()['data']['orderInfo']['skuInfoList'][0]['deviceInfoList'][0]['sn']
        print("获取订单信息成功", res.json())
        print("订单绑定SN：", sn)

        res = self.shop.get_product_deposit(order_sn, sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        res = self.shop.device_allot(order_sn, sn)
        self.assertIsNotNone(res)  # 断言返回值不为空
        print("月付订单设备调拨成功", res.json())


    def tearDown(self):
        """
        测试后的清理工作
        """
        pass

if __name__ == "__main__":
    unittest.main()

