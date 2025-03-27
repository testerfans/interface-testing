import time


class DataFactory:

    def create_order_sn_month(self):
        """
        接口位置：数据构造平台
        接口作用：调用数据构造平台进行下单(月付商品-参数组合-普通下单)
        :return: 订单编号
        """
        import requests
        order_sn = None
        url = "https://testdata.edianzu.cn/api/cases/out?id=7905abb2718d4492ac5c9cff9efd873b"
        try:
            res = requests.get(url=url, timeout=30).json()
            print(res)
            if res.get("code") == 200:
                actual_response = res.get("data").get("actual_response")
                code = actual_response.get("responseCode")
                if code == 0:
                    order_sn = actual_response.get("responsedata").get("main_order_id")
        except Exception as e:
            raise e
        finally:
            return order_sn

    def create_order_sn_year(self):
        """
        接口位置：数据构造平台
        接口作用：调用数据构造平台进行下单(年付商品-参数组合-普通下单)
        :return: 订单编号
        """
        import requests
        order_sn = None
        url = "https://testdata.edianzu.cn/api/cases/out?id=a8248e5119b44089a35283435497ed38"
        try:
            res = requests.get(url=url, timeout=30).json()
            print(res)
            if res.get("code") == 200:
                actual_response = res.get("data").get("actual_response")
                code = actual_response.get("responseCode")
                if code == 0:
                    order_sn = actual_response.get("responsedata").get("main_order_id")
        except Exception as e:
            raise e
        finally:
            return order_sn

    def shop_order_examine(self, orderSn):
        """
        接口位置：数据构造平台
        接口作用：商城订单审核
        :return:
        """
        import requests
        actual_response = None
        url = "https://testdata.edianzu.cn/api/cases/rpc/shop_order_examine"
        data = {
            "orderSn": f"{orderSn}"
        }
        try:
            res = requests.post(url=url, json=data, timeout=30).json()
            print(res)
            if res.get("code") == 200:
                actual_response = res.get("data").get("actual_response")
        except Exception as e:
            raise e
        finally:
            return actual_response

    def shop_order_deliver(self, order_sn):
        """
        接口位置：数据构造平台
        接口作用：调用数据构造平台进行下单(大硬件-商城订单发货并收货)
        :return:
        """
        import requests
        actual_response = None
        url = "https://testdata.edianzu.cn/api/cases/rpc/shop_order_deliver"
        data = {
            "orderSn": f"{order_sn}"
        }
        try:
            res = requests.post(url=url, json=data, timeout=30).json()
            print(res)
            if res.get("code") == 200:
                actual_response = res.get("data").get("actual_response")
        except Exception as e:
            raise e
        finally:
            return actual_response


if __name__ == '__main__':
    df = DataFactory()
    response = df.create_order_sn()
    print(response)
