# 自动化测试框架介绍

## 一、框架介绍

本框架使用python+unittest+requests+httmrunner+excel+log+jenkins(ci部分待接入)实现的接口自动化框架。

* Git地址：http://git.edianzuno.cn/qa1/interface-testing
* 项目维护人：吴越
* python版本：3.12.3

### 目录结构

```python
interfaceTest                                           // 测试框架名称
├── api/                                                // 在 setup 或者 teardown 方法中可能会调用的 api,可以对 api 进行封装
│   └── shipment.py
├── cases/                                              // 用例脚本管理目录,用例执行会从此目录开始找 test_*.py 文件
│   ├── console/                                        // 系统名称:console 代表华清工作台,随意起名即可
│   │   ├── recycle/                                    // 模块名称:组织管理这个模块下的接口用例，模块名必须与ddt.cases 目录中的某个 excel 同名
│   │   │   ├── __init__.py                                 // init 文件，代表此目录是包文件，否则会找不到 case
│   │   │   └── test_doExpressNoticeList.py             // 用例名称: test_doExpressNoticeList.py 中的 doExpressNoticeList 必须在 ddt.case 中存在 recycle.xlsx 文件
│   │   ├── shipment/                                   // 华清的发货管理功能模块，标识分模块管理用例，否则在一个 Excel 内 sheet 页太多用例不好维护
│   │   │   ├── __init__.py
│   │   │   └── test_edit.py
│   │   ├── system/
│   │   │   ├── __init__.py
│   │   │   ├── test_importFromFile.py
│   │   │   └── test_select.py
├── common/                                             // 公共方法目录
│   ├── __init__.py
│   └── common.py                                       // 一些公共方法,比如或者cookie、登录token获取其他方法可以放到common
├── configs/                                            // 配置文件目录
│   ├── email_style.txt                                 // 邮件样式
│   ├── pre_config.ini                                  // pre环境配置
│   └── test_config.ini                                 // test 环境配置
├── ddt/                                                // 数据驱动 Excel 文件和用例执行需要依赖的文件
│   ├── cases/                                          // 用例 Excel文件,支持xlsx 和 .csv 格式，但模板要保持统一
│   │   ├── recycle.xlsx
│   │   ├── shipment.xlsx
│   │   └── system.xlsx
│   ├── download/                                       // 下载文件存放目录
│   └── upload/                                         // 上传文件存放目录
│   │   ├── api_case.xlsx
│   │   └── test_upload.py
├── pictures/                                           // readme 依赖的图片
├── reports/                                            // 测试报告生成目录和报告存放目录
├── templates/                                          // 模板存放目录
│   ├── template.xlsx                                   // Excel 模板
│   └── test_template.py                                // py 用例模板
├── utils/                                              // 库文件
│   ├── asserts.py                                      // 通用的断言方法
│   ├── config_db.py                                    // 数据库配置以及操作方法
│   ├── config_dingding.py                              // 钉钉操作
│   ├── config_email.py                                 // 邮件操作
│   ├── config_http.py                                  // 目前废弃
│   ├── data_decryptor.py                               // 加密数据解密
│   ├── excel_parser.py                                 // excel 用例数据读取和解析
│   ├── log.py                                          // 日志打印
│   ├── report.py                                       // 测试报告生成和聚合
│   ├── request_control.py                              // http请求
│   └── wrappers.py                                     // 装饰器,包括重试、延迟、解密
├── read_config.py                                      // 配置操作
├── readme.md                                           // readme.md 文档
├── requirements.txt                                    // 依赖清单
├── run.ini                                             // 全局的运行配置,包括运行case级别、使用环境
├── run.py                                              // 框架执行入口
└── run_caselist.txt                                    // 用例管理
```

### 依赖库

```python
beautifulsoup4==4.12.3
certifi==2024.8.30
charset-normalizer==3.3.2
et-xmlfile==1.1.0
Faker==30.3.0
HTMLTestRunner-rv==1.1.2
idna==3.10
Jinja2==3.1.4
jsonpath==0.82.2
jsonpath-ng==1.6.1
logzero==1.7.0
MarkupSafe==2.1.5
openpyxl==3.1.5
parameterized==0.9.0
ply==3.11
PyMySQL==1.1.1
pyparsing==3.1.4
python-dateutil==2.9.0.post0
requests==2.32.3
six==1.16.0
soupsieve==2.6
typing_extensions==4.12.2
urllib3==2.2.3
```

### 安装教程

* 从 gitlab 上通过`git pull git@git.edianzuno.cn:qa1/interface-testing.git`获取代码
* 新建



## 二、Excel模板

## 三、用例脚本

## 四、用例的管理

## 五、用例的执行

### 六、用例的执行
