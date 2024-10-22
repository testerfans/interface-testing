import unittest
import os
import inspect
from parameterized import parameterized
import read_config as readConfig
from utils import excel_parser, request_control as rc
from common import common as bizCom
from utils.log import MyLog
from utils.wrappers import *
from utils.asserts import AssertionHandler
from faker import Faker



# 获取当前脚本的文件名（不带扩展名）,脚本名称和Excel sheet页名称保持一致，否则找不到。
sheet_name = os.path.splitext(os.path.basename(inspect.getfile(inspect.currentframe())))[0].split('_', 1)[1]

# 获取当前脚本所在的目录名
script_dir = os.path.basename(os.path.dirname(inspect.getfile(inspect.currentframe())))
# 获取当前脚本所在文件夹下的测试用例数据文件,文件要与所在模块同名
file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{script_dir}.xlsx")
# 获取测试用例数据
case_xls = excel_parser.get_xls(file_path, sheet_name)

config = readConfig.ReadConfig()

# 获取优先级过滤器并转换为大写
priority_filter = config.get_priority_filter()


class Recover(unittest.TestCase):

    def setUp(self):
        """
        测试前的准备工作
        """
        self.log = MyLog.get_log()
        self.logger = self.log.get_logger()
        self.cookies = bizCom.get_admin_cookie()
        self.info = None  # 初始化信息
        self.response = None  # 初始化响应
        self.fake = Faker(locale='zh_CN')
        self.case_name = self.__str__().split('(')[1].split(')')[0]
        self.params = {}
        self.handler = AssertionHandler(self)
        self.init_case()

    @parameterized.expand(case_xls)
    @filter(priority_filter)
    @retry()
    @delay()
    def test_recover(self, case_name, priority, method, uri,
                  content_type, request_type, request_content, assertions, cleanup_needed):
        """
        case描述
        """
        self.start_time = time.time()
        self.assertions = assertions
        self.cleanup_needed = cleanup_needed

        # 第一步：设置请求头。因为请求头各个系统存在特殊的情况，比如token、cookie，所以需要单独在case内设置。
        headers = {"Content-Type": content_type, "Cookie": self.cookies}

        # 第二步：对请求内容进行替换，比如：时间、姓名、手机号等，确保请求是不重复的
        # self.params = {}
        request_content = rc.replace_placeholder(request_content, **self.params)

        # 第三步：发送请求
        self.response = rc.RequestControl(method, uri, headers, request_type, request_content).send_request()

        # 第四步：检查结果
        self.checkResult()

    @skip_teardown_if_skipped
    def tearDown(self):
        """
        测试后的清理工作
        """
        if self.cleanup_needed:
            self.reset_case()

        # 第五步：记录执行结果
        self.end_time = time.time()
        self.log.build_case_line(self.case_name, self.handler.assert_status, self.start_time - self.end_time)

    @decrypt_response
    def checkResult(self):
        """
        检查测试结果
        self.info 在装饰器decrypt_response内已经进行了赋值并且进行了解密动作，后面self.info可以直接进行使用。
        """
        # print(self.info)
        self.handler.fun_assert(self.info, self.assertions)

    def reset_case(self):
        """
        恢复数据状态
        """
        from api.shipment import ConsoleShipment
        cs = ConsoleShipment()
        data = [
        {
            "code": "DDFSDFSDFDSFDSF",
            "id": 345,
            "operationTime": "2022-05-19 16:45:02",
            "operator": "姜磊",
            "productCode": "szs_peijian002sec",
            "productId": 41229,
            "productName": "szs_peijian002sec_8G",
            "saasInstance": 0,
            "status": 1,
            "wareHouseId": 3,
            "wareHouseName": "成品-北京仓"
        }
    ]
        cs.saveDeliverInfoForNewAsset(data)

    def init_case(self):
        from api.shipment import ConsoleShipment

        cs = ConsoleShipment()
        # 获取列表并检查是否为空，如果为空则调用 reset_case() 方法并重新获取
        res = cs.saasFailureDevice_getList("DDFSDFSDFDSFDSF")

        # 初始化尝试次数
        max_retries = 3
        attempts = 0

        # 使用 while 循环，最多尝试 3 次
        while not res.json().get('data') and attempts < max_retries:
            self.reset_case()
            res = cs.saasFailureDevice_getList("DDFSDFSDFDSFDSF")
            attempts += 1

        # 检查如果 data 仍然为空，则抛出异常或执行其他处理
        if not res.json().get('data'):
            self.logger.exception(f"获取数据失败{res.json()}")
            # raise Exception("获取数据失败进行三次重试。")
        else:
            # 获取列表中的第一个 id 并赋值到 self.params
            self.params = {"id": res.json()["data"][0]["id"]}
            self.logger.info(f"{self.case_name}获取到的id为：{self.params}")


if __name__ == "__main__":
    unittest.main()

