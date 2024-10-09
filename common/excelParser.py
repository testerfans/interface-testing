import requests
import readConfig as readConfig
import os
from openpyxl import load_workbook
import csv
from common import configHttp as configHttp


localReadConfig = readConfig.ReadConfig()
proDir = readConfig.proDir
localConfigHttp = configHttp.ConfigHttp()


def get_xls(file_name, sheet_name):
    """
    从 xlsx 或 csv 文件获取接口数据
    :param file_name: 文件名
    :param sheet_name: 仅对 xlsx 文件有效
    :return: 返回解析的行数据
    """
    cls = []
    file_extension = os.path.splitext(file_name)[-1].lower()  # 获取文件扩展名

    # 获取文件的路径
    file_path = os.path.join(proDir, "testFile", 'cases', file_name)

    if file_extension == '.xlsx':
        # 打开 xlsx 文件
        workbook = load_workbook(file_path, data_only=False)  # 确保读取所有原始数据
        sheet = workbook[sheet_name]

        # 遍历表格的所有行
        for row in sheet.iter_rows(values_only=True):
            if row[0] != 'case_name' and row[0] is not None:
                cls.append(list(row))  # 将每一行的值添加到列表中

    elif file_extension == '.csv':
        # 打开 csv 文件
        with open(file_path, mode='r', encoding='utf-8-sig') as csvfile:  # 使用 'utf-8-sig' 处理 BOM
            reader = csv.reader(csvfile)
            header = next(reader)  # 读取标题行

            for row in reader:
                if row[0] != 'case_name' and row[0]:
                    cls.append(row)  # 将每一行的值添加到列表中

    else:
        raise ValueError("不支持的文件格式. 只支持 .xlsx 和 .csv 文件.")

    return cls



if __name__ == "__main__":
   print(get_xls("hr.edianzu.cn.xlsx", "getEmployeeByPage"))

