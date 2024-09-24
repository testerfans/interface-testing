import unittest
from parameterized import parameterized
import readConfig as readConfig
from common import excelParser
from common import configHttp as ConfigHttp
from common import bizCommon as bizCom
from common.log import MyLog

log = MyLog.get_log()
logger = log.get_logger()

# 获取测试用例数据
case_xls = excelParser.get_xls("hr.edianzu.cn.xlsx", "getEmployeeByPage")
localReadConfig = readConfig.ReadConfig()
configHttp = ConfigHttp.ConfigHttp()

# 获取优先级过滤器并转换为大写
priority_filter = localReadConfig.get_priority_filter()


class GetEmployeeByPage(unittest.TestCase):

    def setUp(self):
        """
        测试前的准备工作
        """
        self.cookies = bizCom.get_admin_cookie()
        self.info = None  # 初始化信息
        self.response = None  # 初始化响应

    @parameterized.expand(case_xls)
    def test_getEmployeeByPage(self, case_name, priority,method, uri, path_vars, content_type, params, data, file_name, code, msg):
        """
        测试获取员工接口
        """
        priority = priority.upper()  # 将当前测试用例的优先级转换为大写

        # 如果 priority_filter 为空，则执行所有测试用例
        if priority_filter != '' and priority not in priority_filter:
            self.skipTest(f"Skipped test {case_name} due to priority filter.")

        self.case_name = case_name
        self.method = method
        self.uri = uri
        self.path_vars = path_vars
        self.content_type = content_type
        self.params = params
        self.data = data
        self.file_name = file_name
        self.expected_code = str(code)
        self.expected_msg = msg

        log.build_start_line(self.case_name)
        log.build_case_line(self.case_name, self.expected_code, self.expected_msg)

        # 第一步：设置请求方法
        configHttp.set_method(self.method)

        # 第二步：设置URL
        configHttp.set_url(self.uri)

        # 第三步：设置请求头
        header = {"Content-Type": content_type, "cookie": self.cookies}
        configHttp.set_headers(header)

        # 第四步：发送请求
        self.response = configHttp.send_request(path_vars=path_vars,params=self.params, data=self.data, file_name=self.file_name)

        # 第五步：检查结果
        self.checkResult()
        log.build_end_line(self.case_name)

    def tearDown(self):
        """
        测试后的清理工作
        """
        pass

    def checkResult(self):
        """
        检查测试结果
        """
        self.info = self.response.json()  # 获取响应的JSON数据
        code = str(self.info.get('code'))
        msg = self.info.get('message')
        self.assertEqual(code, self.expected_code, "返回错误码错误！")
        self.assertEqual(msg, self.expected_msg, "返回信息错误！")


if __name__ == "__main__":
    unittest.main()
