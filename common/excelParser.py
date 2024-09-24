import requests
import readConfig as readConfig
import os
from openpyxl import load_workbook
from xml.etree import ElementTree as ElementTree
from common import configHttp as configHttp


localReadConfig = readConfig.ReadConfig()
proDir = readConfig.proDir
localConfigHttp = configHttp.ConfigHttp()


def get_xls(xls_name, sheet_name):
    """
    从 xlsx 文件获取接口数据
    :return: 返回解析的行数据
    """
    cls = []
    # 获取 xlsx 文件的路径
    xls_path = os.path.join(proDir, "testFile", 'case', xls_name)

    # 打开 xlsx 文件
    workbook = load_workbook(xls_path)

    # 根据名称获取指定的工作表
    sheet = workbook[sheet_name]

    # 遍历表格的所有行
    for row in sheet.iter_rows(values_only=True):
        # 跳过标题行（假设第一列是 'case_name'）并确保 'case_name' 不为空
        if row[0] != 'case_name' and row[0] is not None:
            cls.append(list(row))  # 将每一行的值添加到列表中

    return cls



if __name__ == "__main__":
   print(get_xls("hr.edianzu.cn.xlsx", "getEmployeeByPage"))

