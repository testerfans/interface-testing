import unittest
from parameterized import parameterized
import readConfig as readConfig
from common import excelParser
from common import request_control as rc
from common import bizCommon as bizCom
from common.log import MyLog
from common.wrappers import *
from common.asserts import AssertionHandler
from faker import Faker

log = MyLog.get_log()
logger = log.get_logger()

# 获取测试用例数据
case_xls = excelParser.get_xls("recycle.xlsx", "modifyNoticeExpressRemark")
config = readConfig.ReadConfig()

# 获取优先级过滤器并转换为大写
priority_filter = config.get_priority_filter()


class ModifyNoticeExpressRemark(unittest.TestCase):

    def setUp(self):
        """
        测试前的准备工作
        """
        self.cookies = bizCom.get_admin_cookie()
        self.status = None
        self.info = None  # 初始化信息
        self.response = None  # 初始化响应
        self.fake = Faker(locale='zh_CN')
        self.params = {}

    @parameterized.expand(case_xls)
    @filter(priority_filter)
    @retry()
    @delay()
    def test_modifyNoticeExpressRemark(self, case_name, priority, method, uri,
                  content_type, request_type, request_content, assertions):
        """
        case描述
        """
        self.start_time = time.time()
        self.case_name = self.__str__().split('(')[1].split(')')[0]
        self.assertions = assertions

        # 第一步：设置请求头。因为请求头各个系统存在特殊的情况，比如token、cookie，所以需要单独在case内设置。
        headers = {"Content-Type": content_type, "Cookie": self.cookies}

        # 第二步：对请求内容进行替换，比如：时间、姓名、手机号等，确保请求是不重复的
        self.params = {"remark": self.fake.sentence()}
        request_content = rc.replace_placeholder(request_content, **self.params)

        # 第三步：发送请求
        self.response = rc.RequestControl(method, uri, headers, request_type, request_content).send_request()

        # 第四步：检查结果
        self.checkResult()

        # 第五步：记录执行结果
        self.end_time = time.time()
        log.build_case_line(self.case_name, self.status, self.start_time - self.end_time)

    def tearDown(self):
        """
        测试后的清理工作
        """
        pass

    @decrypt_response
    def checkResult(self):
        """
        检查测试结果
        self.info 在装饰器decrypt_response内已经进行了赋值并且进行了解密动作，后面self.info可以直接进行使用。
        """
        # print(self.info)
        handler = AssertionHandler(self)
        handler.fun_assert(self.info, self.assertions)


if __name__ == "__main__":
    unittest.main()

