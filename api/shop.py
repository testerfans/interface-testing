import json
from datetime import date, timedelta

from jinja2.lexer import operator_re

import read_config as readConfig
from utils import request_control
from common import common as bizCom

config = readConfig.ReadConfig()


class Shop:

    def compulsory_renewal(self, order_no):  # 手动续租
        cookies = bizCom.get_cookie()
        uri = "/order/automaticRenewal2ERP"
        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}
        data = f"orderId={order_no}"
        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()
        return response

    def device_allot(self, order_no, sn):  # 设备调拨
        cookies = bizCom.get_cookie()
        uri = "/api/group/deviceAllotForCms"
        headers = {"Content-Type": "application/json;charset=UTF-8", "Cookie": cookies}
        data = {
    "fromCustomerId": 20118047,
    "toCustomerId": 20118048,
    "fromOrderId": f"{order_no}",
    "isPrototypeRetained": 0,
    "userRemark": 'null',
    "skuAllocateList": [
        {
            "isSnManage": 'true',
            "num": 1,
            "skuId": 99428480,
            "snList": [
                f"{sn}"
            ]
        }
    ],
    "allocateDate": f"{(date.today()+timedelta(days=1)).strftime('%Y-%m-%d')}",
    "isReNew": 0,
    "autoTransfer": 0
}
        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "json", json.dumps(data))
        # 发送请求
        response = rc.send_request()
        return response

    def get_product_deposit(self, order_no, sn):
        cookies = bizCom.get_cookie()
        uri = "/api/group/getProductDepositForCms"
        headers = {"Content-Type": "application/json;charset=UTF-8", "Cookie": cookies}
        data = {
    "fromCustomerId": 20118047,
    "toCustomerId": 20118048,
    "fromOrderId": f"{order_no}",
    "skuAllocateList": [
        {
            "isSnManage": 'true',
            "num": 1,
            "skuId": 99520525,
            "snList": [
                f"{sn}"
            ]
        }
    ],
    "allocateDate": f"{(date.today()+timedelta(days=1)).strftime('%Y-%m-%d')}"
}
        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "json", json.dumps(data))
        # 发送请求
        response = rc.send_request()
        return response

    def query_device_list(self, order_no):  # 获取订单信息
        cookies = bizCom.get_cookie()
        uri = "/api/group/queryDeviceListForCms"
        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}
        data = f"toCustomerId=20118048&fromCustomerId=20118047&orderId={order_no}&sn="
        # 初始化请求实例
        rc = request_control.RequestControl("GET", uri, headers, "data", data)
        # 发送请求
        response = rc.send_request()
        return response

    def modify_order_start_date(self, order_no):  # 修改账单起租日
        cookies = bizCom.get_cookie()
        uri = "/dubbo/billQuery/modifyOrderStartDate"
        headers = {"Content-Type": "application/json;charset=UTF-8", "Cookie": cookies}
        data = {
    "orderId": f"{order_no}",
    "startDate": f"{(date.today()+timedelta(days=2)).strftime('%Y%m%d')}"
}
        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "json", json.dumps(data), "test-bill.edianzu.cn")
        # 发送请求
        response = rc.send_request()
        return response

    def execute_scheduled_task(self, order_no):  # 执行定时任务
        cookies = bizCom.get_cookie()
        uri = "/jobinfo/trigger"
        headers = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "Cookie": cookies}
        data = f"id=206&executorParam={order_no}"
        # 初始化请求实例
        rc = request_control.RequestControl("POST", uri, headers, "data", data, "test-scheduler.edianzu.cn")
        # 发送请求
        response = rc.send_request()
        return response


if __name__ == "__main__":
    cs = Shop()
    # res = cs.query_device_list("2025032720118047015")
    # print(res.json())
    # sn = res.json()['data']['orderInfo']['skuInfoList'][0]['deviceInfoList'][0]['sn']
    # print(sn)

    res = cs.execute_scheduled_task("2025032720118047015")
    print(res.json())
