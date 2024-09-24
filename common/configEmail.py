# coding:utf-8

import os
import smtplib
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
import threading
import readConfig as readConfig
from common.report import Report
from email import encoders

report = Report()
localReadConfig = readConfig.ReadConfig()


class Email:
    def __init__(self):
        global host, user, password, port, sender, title
        host = localReadConfig.get_email("mail_host")
        user = localReadConfig.get_email("mail_user")
        password = localReadConfig.get_email("mail_pass")
        port = localReadConfig.get_email("mail_port")
        sender = localReadConfig.get_email("sender")
        title = localReadConfig.get_email("subject")
        # content = localReadConfig.get_email("content")

        # get receiver list
        self.value = localReadConfig.get_email("receiver")
        self.receiver = []
        for n in str(self.value).split("/"):
            self.receiver.append(n)

        # defined email subject
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.subject = "接口测试报告" + " " + date
        self.msg = MIMEMultipart('related')
        self.report_path = report.get_report_path()

    def config_header(self):
        """
        defined email header include subject, sender and receiver
        :return:
        """
        self.msg['subject'] = self.subject
        self.msg['from'] = sender
        self.msg['to'] = ";".join(self.receiver)

    def config_content(self):
        """
        write the content of email
        :return:
        """
        f = open(os.path.join(readConfig.proDir, 'configs', 'emailStyle.txt'))
        content = f.read()
        f.close()
        content_plain = MIMEText(content, 'html', 'UTF-8')
        self.msg.attach(content_plain)

    def send_email(self, report_path):
        """
        Send email with the combined report as an attachment.
        :param report_path: Path to the directory containing the report file
        :return:
        """
        self.config_header()
        self.config_content()

        # 构建报告文件路径
        combined_report_path = os.path.join(report_path, 'report_combined.html')

        # 添加报告文件作为附件
        if os.path.exists(combined_report_path):
            with open(combined_report_path, 'rb') as report_file:
                report_attachment = MIMEBase('application', 'octet-stream')
                report_attachment.set_payload(report_file.read())
                encoders.encode_base64(report_attachment)
                report_attachment.add_header('Content-Disposition',
                                             f'attachment; filename={os.path.basename(combined_report_path)}')
                self.msg.attach(report_attachment)
        else:
            print(f"报告文件不存在: {combined_report_path}")

        try:
            smtp = smtplib.SMTP()
            smtp.connect(host)
            smtp.login(user, password)
            smtp.sendmail(sender, self.receiver, self.msg.as_string())
            smtp.quit()
        except Exception as ex:
            print(ex)

class MyEmail:
    email = None
    mutex = threading.Lock()

    def __init__(self):
        pass

    @staticmethod
    def get_email():

        if MyEmail.email is None:
            MyEmail.mutex.acquire()
            MyEmail.email = Email()
            MyEmail.mutex.release()
        return MyEmail.email


if __name__ == "__main__":
    email = MyEmail.get_email()
