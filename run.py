# coding:utf-8
# @Author  : 吴越
# @Time    : 2024/10/10
# @Desc    : 运行所有用例入口文件
# @Modify  : 吴越
# @File    : run.py

import os
import unittest
import read_config as readConfig
from HTMLTestRunner import HTMLTestRunner
from utils.config_email import MyEmail
from utils import report
from utils.log import MyLog
from utils.config_dingding import DingTalkNotifier

config = readConfig.ReadConfig()
report = report.Report()

log = MyLog.get_log()
logger = log.get_logger()


class AllTest:
    def __init__(self):
        self.report_path = report.report_path
        self.email_on_off = config.get_email("on_off")
        self.case_list_file = os.path.join(readConfig.pro_dir, "run_caselist.ini")
        self.case_file = os.path.join(readConfig.pro_dir, "cases")
        self.dingding_on_off = config.get_dingding("on_off")
        self.caseList = []
        self.email = MyEmail.get_email()
        self.dingding = DingTalkNotifier()
        # self.logger = logger

    def set_case_list(self):
        """
        set cases list
        :return:
        """
        fb = open(self.case_list_file, "r", encoding='utf-8')
        for value in fb.readlines():
            data = str(value).strip()
            if data.startswith('test_'):
                self.caseList.append(data.replace("\n", ""))
        fb.close()

    def set_case_suite(self):
        """
        Set cases suite
        :return: unittest.TestSuite or None
        """
        self.set_case_list()
        test_suite = unittest.TestSuite()
        suite_module = []

        if len(self.caseList) == 0:
            # 发现测试用例
            print("执行所有用例!")
            discover = unittest.defaultTestLoader.discover(
                start_dir=self.case_file,
                top_level_dir=self.case_file
            )
            # 将发现的测试用例添加到 suite_module
            suite_module.extend(discover)  # 使用 extend 而不是 append
        else:
            for case in self.caseList:
                case_name = case.split("/")[-1]
                case_name = case_name.split(".")[0]
                # print(case_name + ".py")

                # 发现测试用例
                discover = unittest.defaultTestLoader.discover(
                    start_dir=self.case_file,
                    pattern=case_name + '.py',
                    top_level_dir=self.case_file
                )
                # 将发现的测试用例添加到 suite_module
                suite_module.extend(discover)  # 使用 extend 而不是 append

        # 添加测试用例到 test_suite
        for suite in suite_module:
            test_suite.addTests(suite)  # 直接添加测试用例

        return test_suite if suite_module else None

    def run(self):
        """
        run test
        :return:
        """
        logger.info('测试环境为%s', config.get_env())
        logger.info("*********测试开始*********")
        try:
            suite = self.set_case_suite()
            print("用例总数:",suite.countTestCases())
            if suite is not None:
                runner = HTMLTestRunner(log=False, verbosity=1, output=self.report_path, title='自动化测试报告',
                                        report_name='report', open_in_browser=True, description="自动化测试执行报告")
                runner.run(suite)

                # 创建聚合测试报告
                report.create_combined_report()
            else:
                logger.info("没有要执行的用例.")
        except Exception as ex:
            print(str(ex))
        finally:
            logger.info("*********测试结束*********")
            if self.dingding_on_off == 'on':
                self.dingding.send_dingtalk_notification()
            elif self.dingding_on_off == 'off':
                logger.info("不发送钉钉通知.")
            else:
                logger.warning("开关状态错误.")

            if self.email_on_off == 'on':
                self.email.send_email(report_path=report.get_report_path())
            elif self.email_on_off == 'off':
                logger.info("不发送邮件.")
            else:
                logger.warning("开关状态错误.")


if __name__ == '__main__':
    obj = AllTest()
    obj.run()