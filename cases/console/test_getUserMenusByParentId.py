import unittest
from parameterized import parameterized
import readConfig as readConfig
from common import excelParser
from common import configHttp as ConfigHttp
from common import bizCommon as bizCom
from common.log import MyLog
from common.wrappers import *
from common.asserts import AssertionHandler

log = MyLog.get_log()
logger = log.get_logger()

# 获取测试用例数据
case_xls = excelParser.get_xls("console.edianzu.cn.xlsx", "getUserMenusByParentId")
localReadConfig = readConfig.ReadConfig()
configHttp = ConfigHttp.ConfigHttp()

# 获取优先级过滤器并转换为大写
priority_filter = localReadConfig.get_priority_filter()


class GetUserMenusByParentId(unittest.TestCase):

    def setUp(self):
        """
        测试前的准备工作
        """
        self.cookies = bizCom.get_admin_cookie()
        self.status = None
        self.info = None  # 初始化信息
        self.response = None  # 初始化响应

    @parameterized.expand(case_xls)
    @filter(priority_filter)
    @retry()
    @delay()
    def test_getUserMenusByParentId(self, case_name, priority, method, uri, path_vars,
                                              content_type, params, data, file_name, assertions):
        """
        case描述
        """
        self.start_time = time.time()
        self.case_name = self.__str__().split('(')[1].split(')')[0]
        self.method = str(method)
        self.uri = str(uri)
        self.path_vars = path_vars
        self.content_type = str(content_type)
        self.params = str(params)
        self.data = str(data)
        self.file_name = str(file_name)
        self.assertions = str(assertions)

        # 第一步：设置请求方法
        configHttp.set_method(self.method)

        # 第二步：准备请求url
        configHttp.set_url(self.uri)

        # 第三步：设置请求头
        header = {"Content-Type": self.content_type, "Cookie": self.cookies}
        configHttp.set_headers(header)

        # 第四步：发送请求,使用指定的参数发送请求,如果要发送带路径参数的请求，需要传入path_vars参数
        self.response = configHttp.send_request(path_vars=path_vars, params=self.params, data=self.data,
                                                file_name=self.file_name)

        # 第五步：检查结果
        self.checkResult()

        # 第六步：记录执行结果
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
        print(self.info)
        handler = AssertionHandler(self)
        self.status = handler.fun_assert(self.info, self.assertions)


if __name__ == "__main__":
    unittest.main()

