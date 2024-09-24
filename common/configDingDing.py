import os
import requests
import json
from bs4 import BeautifulSoup
from common.report import Report
from readConfig import ReadConfig

report = Report()
localReadConfig = ReadConfig()

class DingTalkNotifier:
    def __init__(self):
        self.report_path = report.get_report_path()
        self.callback_url = localReadConfig.get_dingding("callback_url")
        self.message = ''

    def parse_report(self):
        """从指定路径下解析报告并返回结果"""
        file_name = 'report_combined.html'
        report_file = os.path.join(self.report_path, file_name)

        # 检查文件是否存在
        if not os.path.exists(report_file):  # 这里使用 report_file
            return "报告文件不存在"

        # 解析 HTML
        with open(report_file, 'r', encoding='utf-8') as file:
            html_content = file.read()

        soup = BeautifulSoup(html_content, 'html.parser')

        # 查找具有特定 ID 的 <tr>
        total_row = soup.find('tr', {'id': 'total_row'})

        if total_row:
            # 提取数据
            cells = total_row.find_all('td')
            total = cells[1].text
            pass_count = cells[2].text
            fail_count = cells[3].text
            error_count = cells[4].text

            # 格式化输出
            result = f"Total:{total}  Pass:{pass_count}  Fail:{fail_count}  Error:{error_count}"
            return result
        else:
            return "未找到指定的总行。"

    def send_dingtalk_notification(self):
        """发送钉钉通知消息"""
        self.message = self.parse_report()
        headers = {
            'Content-Type': 'application/json'
        }

        payload = json.dumps({
            "at": {
                "atUserIds": [
                ],
                "isAtAll": False
            },
            "text": {
                "content": f'测试执行完成,执行情况:{self.message}'
            },
            "msgtype": "text"
        })

        try:
            # 发送请求
            response = requests.post(url=self.callback_url, headers=headers, data=payload)
            # 检查响应b'{"errcode":0,"errmsg":"ok"}'
            errcode = response.json().get('errcode')
            if response.status_code == 200 and errcode == 0:
                return "通知发送成功"
            else:
                return f"通知发送失败: {response.text}"
        except Exception as e:
            return f"发送通知时发生错误: {str(e)}"


# 示例用法
if __name__ == "__main__":
    notifier = DingTalkNotifier()
    # 解析报告
    report_path = '/Users/edy/Downloads/interfaceTest/reports/2024-09-24 17-20-05'  # 替换为你的报告路径
    # result = notifier.parse_report(report_path)
    # print(result)

    # 发送钉钉通知
    notification_response = notifier.send_dingtalk_notification()
    print(notification_response)
