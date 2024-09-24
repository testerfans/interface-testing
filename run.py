# coding:utf-8
# @Author  : 吴越
# @Time    : 2019/5/15 0015 15:07
# @Desc    : 运行所有用例入口文件
# @Modify  : 吴越
# @File    : run.py

import os
import unittest
import readConfig as readConfig
from HTMLTestRunner import HTMLTestRunner
from common.configEmail import MyEmail
from common import report
from common.log import MyLog
from common.configDingDing import DingTalkNotifier
localReadConfig = readConfig.ReadConfig()
log = MyLog.get_log()
logger = log.get_logger()
report = report.Report()


class AllTest:
    def __init__(self):
        self.report_path = report.report_path
        self.email_on_off = localReadConfig.get_email("on_off")
        self.case_list_file = os.path.join(readConfig.proDir, 'configs', "caselist.txt")
        self.case_file = os.path.join(readConfig.proDir, "cases")
        self.dingding_on_off = localReadConfig.get_dingding("on_off")
        self.caseList = []
        self.email = MyEmail.get_email()
        self.dingding = DingTalkNotifier()
        # self.logger = logger

    def set_case_list(self):
        """
        set case list
        :return:
        """
        fb = open(self.case_list_file)
        for value in fb.readlines():
            data = str(value)
            if data != '' and not data.startswith("#"):
                self.caseList.append(data.replace("\n", ""))
        fb.close()

    def set_case_suite(self):
        """
        Set case suite
        :return: unittest.TestSuite or None
        """
        self.set_case_list()
        test_suite = unittest.TestSuite()
        suite_module = []

        for case in self.caseList:
            case_name = case.split("/")[-1]
            print(case_name + ".py")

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
        logger.info('测试环境为%s', localReadConfig.get_env())
        logger.info("*********TEST START*********")
        try:
            suit = self.set_case_suite()
            if suit is not None:
                runner = HTMLTestRunner(log=False, verbosity=1, output=self.report_path, title='Test report',
                                        report_name='report', open_in_browser=True, description="HTMLTestReport")
                runner.run(suit)

                # 创建聚合测试报告
                report.create_combined_report()
            else:
                logger.info("Have no case to test.")
        except Exception as ex:
            print(str(ex))
        finally:
            logger.info("*********TEST END*********")
            if self.dingding_on_off == 'on':
                self.dingding.send_dingtalk_notification()
            elif self.dingding_on_off == 'off':
                logger.info("Doesn't send dingding notification.")
            else:
                logger.warning("Unknow state.")

            if self.email_on_off == 'on':
                self.email.send_email(report_path=report.get_report_path())
            elif self.email_on_off == 'off':
                logger.info("Doesn't send report email to developer.")
            else:
                logger.warning("Unknow state.")


if __name__ == '__main__':
    obj = AllTest()
    obj.run()