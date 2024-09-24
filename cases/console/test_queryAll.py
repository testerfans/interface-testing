import unittest
from parameterized import parameterized
import readConfig as readConfig
from common import excelParser
from common import configHttp as ConfigHttp
from common import bizCommon as bizCom
from common.log import MyLog
from common.wrappers import *

log = MyLog.get_log()
logger = log.get_logger()

# 获取测试用例数据
case_xls = excelParser.get_xls("console.edianzu.cn.xlsx", "queryAll")
localReadConfig = readConfig.ReadConfig()
configHttp = ConfigHttp.ConfigHttp()

# 获取优先级过滤器并转换为大写
priority_filter = localReadConfig.get_priority_filter()


class QueryAll(unittest.TestCase):

    def setUp(self):
        """
        测试前的准备工作
        """
        self.cookies = bizCom.get_admin_cookie()
        self.info = None  # 初始化信息
        self.response = None  # 初始化响应

    @parameterized.expand(case_xls)
    @filter(priority_filter)
    @retry()
    @delay()
    def test_queryAll(self, case_name, priority, method, uri, path_vars, content_type, params, data, file_name, assert_content, code, msg):
        """
        测试获取员工接口
        """
        self.case_name = str(case_name)
        self.method = str(method)
        self.uri = str(uri)
        self.path_vars = path_vars
        self.content_type = str(content_type)
        self.params = str(params)
        self.data = str(data)
        self.file_name = str(file_name)
        self.assert_content = str(assert_content)
        self.expected_code = str(code)
        self.expected_msg = str(msg)

        log.build_start_line(self.case_name)
        log.build_case_line(self.case_name, self.expected_code, self.expected_msg)

        # 第一步：设置请求方法
        configHttp.set_method(self.method)

        # 第二步：准备请求url
        configHttp.set_url(self.uri)

        # 第三步：设置请求头
        content_type = self.content_type
        header = {"Content-Type": content_type, "Cookie": self.cookies, "call-model": "Data-Security-Web-v1.0"}
        # header = {"Content-Type": content_type, "Cookie": self.cookies}
        configHttp.set_headers(header)

        # 第四步：发送请求,使用指定的参数发送请求,如果要发送带路径参数的请求，需要传入path_vars参数
        self.response = configHttp.send_request(path_vars=path_vars, params=self.params, data=self.data, file_name=self.file_name)

        if self.response is None:
            logger.error("response is None")
            return

        # print(self.response.text)

        # 第六步：检查结果
        self.checkResult()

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
        code = str(self.info.get('code'))
        msg = self.info.get('message')
        if code == '0':
            self.assertEqual(code, self.expected_code, f"期望代码: {self.expected_code}, 实际代码: {code}")
            self.assertEqual(msg, self.expected_msg, f"期望消息: {self.expected_msg}, 实际消息: {msg}")
            self.assertIn(self.assert_content, str(self.info), f"期望消息: {self.assert_content}, 实际消息: {self.info}")
        else:
            self.assertEqual(code, self.expected_code, f"期望代码: {self.expected_code}, 实际代码: {code}")
            self.assertEqual(msg, self.expected_msg, f"期望消息: {self.expected_msg}, 实际消息: {msg}")

        log.build_end_line(self.case_name)

if __name__ == "__main__":
    unittest.main()

