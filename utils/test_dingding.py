import requests

def send_dingtalk_notification(callback_url, file_path):
    # 读取文件内容
    with open(file_path, 'r',encoding='utf-8') as file:
        files = {'file': file}

        # 上传文件
        upload_url = "https://oapi.dingtalk.com/media/upload?access_token=9635733cefcc9133a22c59f1d9ca4f33dd1ca52af13ca261d44c89bcd96126dd&type=file"
        response = requests.post(upload_url, files=files)

        if response.status_code == 200:
            media_id = response.json().get("media_id")
            if media_id:
                # 发送文件通知
                data = {
                    "msgtype": "file",
                    "file": {
                        "media_id": media_id
                    }
                }
                response = requests.post(callback_url, json=data)

                if response.status_code == 200:
                    print("通知发送成功！")
                else:
                    print(f"通知发送失败，状态码: {response.status_code}")
                    print(f"错误信息: {response.text}")
            else:
                print("获取 media_id 失败，返回数据:", response.json())
        else:
            print(f"文件上传失败，状态码: {response.status_code}")
            print(f"错误信息: {response.text}")


if __name__ == "__main__":
    callback_url = "https://oapi.dingtalk.com/robot/send?access_token=9635733cefcc9133a22c59f1d9ca4f33dd1ca52af13ca261d44c89bcd96126dd"
    file_path = "/Users/edy/Downloads/interfaceTest/reports/2024-09-24 16-03-33/report_24-09-24 04-03-34.html"  # 替换为你的测试报告文件路径
    send_dingtalk_notification(callback_url, file_path)