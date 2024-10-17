import os
import csv
from openpyxl import load_workbook
import read_config

pro_dir = read_config.pro_dir


def get_xls(file_path, sheet_name):
    """
    从 xlsx 或 csv 文件获取接口数据
    :param file_path: 文件完整路径
    :param sheet_name: 仅对 xlsx 文件有效
    :return: 返回解析的行数据
    """
    cls = []
    file_extension = os.path.splitext(file_path)[-1].lower()  # 获取文件扩展名

    # 获取文件的路径
    if os.path.exists(file_path):
        if file_extension == '.xlsx':
            # 打开 xlsx 文件
            workbook = load_workbook(file_path, data_only=False)  # 确保读取所有原始数据
            sheet = workbook[sheet_name]

            # 获取第一行 (表头) 并过滤空的列
            header = next(sheet.iter_rows(values_only=True))
            valid_column_indices = [i for i, value in enumerate(header) if value]  # 获取非空列的索引

            # 遍历表格的所有行
            for row in sheet.iter_rows(values_only=True):
                # 只获取不为空的列
                filtered_row = [row[i] for i in valid_column_indices]
                if filtered_row[0] != 'case_name' and filtered_row[0] is not None:
                    cls.append(filtered_row)  # 将每一行的值添加到列表中

        elif file_extension == '.csv':
            # 打开 csv 文件
            with open(file_path, mode='r', encoding='utf-8-sig') as csvfile:  # 使用 'utf-8-sig' 处理 BOM
                reader = csv.reader(csvfile)
                header = next(reader)  # 读取标题行
                valid_column_indices = [i for i, value in enumerate(header) if value]  # 获取非空列的索引

                for row in reader:
                    # 只获取不为空的列
                    filtered_row = [row[i] for i in valid_column_indices]
                    if filtered_row[0] != 'case_name' and filtered_row[0]:
                        cls.append(filtered_row)  # 将每一行的值添加到列表中

        else:
            raise ValueError("不支持的文件格式. 只支持 .xlsx 和 .csv 文件.")
    else:
        print("文件不存在")

    return cls




if __name__ == "__main__":
    # print(get_xls("hr.xlsx", "getEmployeeByPage"))
    # 示例调用
    file_name = "hr.xlsx"
    sheet_name = "getEmployeeByPage"

