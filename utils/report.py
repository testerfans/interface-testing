import os
import glob
import shutil
import read_config
from datetime import datetime
from email.mime.text import MIMEText


folder = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
pro_dir = read_config.pro_dir


class Report:
    def __init__(self):
        self.report_path = os.path.join(pro_dir, "reports")
        if not os.path.exists(self.report_path):
            os.mkdir(self.report_path)
        else:
            folders = [os.path.join(self.report_path, d) for d in os.listdir(self.report_path) if os.path.isdir(os.path.join(self.report_path, d))]
            folders.sort(key=os.path.getctime, reverse=True)

            # 只保留最近的 5 个文件夹，删除其余文件夹
            if len(folders) > 5:
                for f in folders[5:]:
                    shutil.rmtree(f)
        #
        # if not os.path.exists(self.report_path):
        #     os.mkdir(self.report_path)

        # folder = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
        self.report_path = os.path.join(self.report_path, folder)

        if not os.path.exists(self.report_path):
            os.mkdir(self.report_path)

    def get_report_path(self):
        return self.report_path

    def create_combined_report(self):
        """
        Combine the dynamically found report HTML, stylesheet, and JavaScript into a single HTML file.
        """
        # 获取文件夹路径
        report_path = self.report_path

        # 查找以 'report_' 开头的 HTML 文件
        report_files = glob.glob(os.path.join(report_path, 'report_*.html'))

        if not report_files:
            print("No report files found.")
            return

        # 获取第一个找到的 report 文件
        report_file = report_files[0]

        # CSS 和 JS 文件路径
        css_file = os.path.join(report_path, 'stylesheet.css')
        js_file = os.path.join(report_path, 'script.js')

        # 生成的合并报告文件名
        combined_report_path = os.path.join(report_path, 'report_combined.html')

        with open(combined_report_path, 'w', encoding='utf-8') as outfile:
            # 写入HTML头部信息，插入CSS内容
            with open(report_file, 'r', encoding='utf-8') as rf:
                for line in rf:
                    if '<link rel="stylesheet"' in line:
                        # 插入CSS内容
                        outfile.write('<style>\n')
                        if os.path.exists(css_file):
                            with open(css_file, 'r', encoding='utf-8') as cssf:
                                outfile.write(cssf.read())
                        outfile.write('\n</style>\n')
                    elif '<script src="script.js"></script>' in line:
                        # 插入JavaScript内容
                        outfile.write('<script>\n')
                        if os.path.exists(js_file):
                            with open(js_file, 'r', encoding='utf-8') as jsf:
                                outfile.write(jsf.read())
                        outfile.write('\n</script>\n')
                    else:
                        # 复制其他HTML内容
                        outfile.write(line)

        # print(f"Combined report created at: {combined_report_path}")

        # 将生成的 HTML 文件作为邮件附件
        with open(combined_report_path, 'r', encoding='utf-8') as report_file:
            file_html = MIMEText(report_file.read(), 'base64', 'utf-8')
            file_html['Content-Type'] = 'application/octet-stream'
            file_html['Content-Disposition'] = f'attachment; filename="{os.path.basename(combined_report_path)}"'
            # msg.attach(filehtml)
        return file_html, combined_report_path

