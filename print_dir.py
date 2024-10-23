import os

def generate_readme_structure(startpath):
    def generate_structure(current_path, indent_level=0):
        indent = '|   ' * indent_level  # 用于表示层级
        structure = ""

        # 获取所有文件和文件夹并按字母顺序排序，过滤掉以 '.' 开头的文件和 '__pycache__' 文件夹
        items = sorted(item for item in os.listdir(current_path)
                       if not item.startswith('.') and item != '__pycache__')

        # 将文件夹和文件分开排序
        folders = sorted(item for item in items if os.path.isdir(os.path.join(current_path, item)))
        files = sorted(item for item in items if os.path.isfile(os.path.join(current_path, item)))

        # 先添加文件夹，再添加文件
        for i, item in enumerate(folders + files):
            item_path = os.path.join(current_path, item)
            is_last = (i == len(folders + files) - 1)  # 判断是否是最后一个项目
            connector = '|-- ' if is_last else '|-- '  # 根据是否是最后一个项目选择连接符

            # 如果是目录，打印并添加 '/'
            if os.path.isdir(item_path):
                structure += f"{indent}{connector}{item}/\n"  # 目录后面加 '/'
                structure += generate_structure(item_path, indent_level + 1)  # 递归生成结构
            else:
                structure += f"{indent}{connector}{item}\n"  # 如果是文件，直接打印

        return structure

    return generate_structure(startpath)


    # 获取当前项目的根目录
    project_root = os.path.abspath(startpath)
    structure = "# Project Structure\n\n## Directory Structure\n\n"
    structure += generate_structure(project_root)
    return structure

if __name__ == "__main__":
    # 使用当前文件所在的目录作为起始目录生成结构
    readme_structure = generate_readme_structure(os.path.dirname(__file__))
    print(readme_structure)

"""
interfaceTest                                          // 测试框架名称
|-- api/                                               // 根据模块抽象出来的类和方法 方便在其他脚本中进行调用
|   |-- shipment.py                                     
|-- cases/                                             // 用例管理文件夹
|   |-- console/                                       // 系统名称 中文英文均可
|   |   |-- 发货管理/                                   // 系统下的一个大功能模块 如华清的发货管理
|   |   |   |-- 包裹查询/                               // 大功能模块下的子功能模块 如 发货管理-包裹查询 模块需要与 excel 同名 
|   |   |   |   |-- __init__.py
|   |   |   |   |-- test_select.py                     // 具体模块下的测试脚本 脚本的test_xxx.py  xxx 部分与 excel 内sheet同名
|   |   |   |   |-- 包裹查询.xlsx                       // 此模块下测试用例数据 脚本和用例存放到相同的目录下进行管理 方便维护
|   |   |   |-- 快递查询/
|   |   |   |-- 订单管理/
|   |   |-- __init__.py
|   |   |-- console.xlsx                               // 进入系统时候的一些接口用例 可以放到最外层管理
|   |   |-- test_getUserMenusByParentId.py
|-- common/                                            // 一些业务上的公共方法 如登录获取cookie等
|   |-- __init__.py
|   |-- common.py
|-- configs/                                           // 配置文件
|   |-- email_style.txt                                // 邮件格式配置         
|   |-- pre_config.ini                                 // PRE 环境配置
|   |-- test_config.ini                                // TEST 环境配置
|-- files/                                             // 文件管理文件夹
|   |-- download/                                      // 文件下载目录
|   |-- pictures/                                      // readme.md 文件的图片
|   |-- upload/                                        // 用例使用到的 file 文件存放路径
|-- reports/                                           // 测试报告目录
|   |-- 2024-10-17 16-01-47/                           // 每次执行的测试报告目录 存放 .html 报告和 .log 文件
|-- templates/                                         // 用例模板和脚本模板
|   |-- template.xlsx                                  // excel 维护的用例模板
|   |-- test_template.txt                               // 脚本模板
|-- utils/                                             // 公共方法库
|   |-- asserts.py                                     // 断言方法
|   |-- config_db.py                                   // 数据库链接以及配置
|   |-- config_dingding.py                             // 钉钉通知
|   |-- config_email.py                                // 邮件发送
|   |-- data_decryptor.py                              // 加密数据解密
|   |-- excel_parser.py                                // excel 数据处理
|   |-- log.py                                         // 日志处理
|   |-- report.py                                      // 测试报告处理
|   |-- request_control.py                             // http 请求控制 根据 excel 用例数据封装请求
|   |-- wrappers.py                                    // 各种装饰器方法 减少代码量
|-- read_config.py                                     // 配置文件操作
|-- readme.md                                          // readme 文件
|-- requirements.txt                                   // requirements.txt 安装的包列表
|-- run.ini                                            // 运行配置 是否开启 log
|-- run.py                                             // 测试用例执行入口
|-- run_caselist.ini                                   // 运行的用例列表
"""

"""
master
├── dv_console_branch       // 华清分支
├── dev_hr_branch           // 人力分支
├── dev_crm_branch          // crm分支
└── dev_system_branch       // xx系统分支
"""

"""
request_content = {
"sku_name": "联想蓝色笔记本",
"sku_remark":"这个笔记本比较贵",
}
"""