
class Tools:

    # 提取所有 id 的函数
    def extract_ids(self,data):
        ids = []
        def recursive_extract(obj):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if key == 'id':
                        ids.append(value)
                    else:
                        recursive_extract(value)
            elif isinstance(obj, list):
                for item in obj:
                    recursive_extract(item)

        recursive_extract(data)
        return ",".join(map(str, ids))

