import time

import requests
import json
from os.path import expanduser
from requests.auth import HTTPBasicAuth
import pandas as pd
from time import sleep
import os
import traceback

# 加载凭据文件
with open('brain.txt') as f:
    credentials = json.load(f)

# 从字典中提取用户名和密码
username, password = credentials

# 验证凭据是否正确
if not username or not password:
    print("错误：凭据文件格式不正确，缺少用户名或密码")
    exit(1)
print(f"使用用户 {username} 进行认证")

# 创建会话对象
sess = requests.Session()

# 设置基本身份验证
sess.auth = HTTPBasicAuth(username, password)

# 向API发送POST请求进行身份验证
response = sess.post('https://api.worldquantbrain.com/authentication')

# 打印响应状态和内容以调试
print(response.status_code)
print(response.json())


# def get_datafields(
#         s,
#         instrument_type: str = 'EQUITY',
#         region: str = 'USA',
#         delay: int = 1,
#         universe: str = 'TOP3000',
#         dataset_id: str = '',
#         data_type: str = 'MATRIX',
#         search: str = '',
#         max_retries: int = 3,
#         retry_delay: int = 10
# ):
#     offset = 0
#     datafields_list = []
#     retry_count = 0
#
#     while True:
#         try:
#             url_template = "https://api.worldquantbrain.com/data-fields?" + \
#                            f"&instrumentType={instrument_type}" + \
#                            f"&region={region}&delay={str(delay)}&universe={universe}&dataset.id={dataset_id}&limit=50" + \
#                            f"&offset={offset}" + \
#                            f"&type={data_type}"
#
#             url_template += (f"&search={search}" if search else "")
#             resp = sess.get(url_template)
#
#             # 检查速率限制
#             if resp.status_code == 429:
#                 print(f"触发 API 速率限制，等待 {retry_delay*3} 秒后重试...")
#                 sleep(retry_delay)
#                 retry_count += 1
#                 if retry_count >= max_retries:
#                     print("已达到最大重试次数，放弃获取数据")
#                     break
#                 continue
#
#             results = resp.json()
#
#             if 'results' not in results:
#                 print(f"Unexpected response: {results}")
#                 # 检查是否是速率限制错误
#                 if 'rate limit' in str(results).lower():
#                     print(f"触发 API 速率限制，等待 {retry_delay} 秒后重试...")
#                     sleep(retry_delay)
#                     retry_count += 1
#                     if retry_count >= max_retries:
#                         print("已达到最大重试次数，放弃获取数据")
#                         break
#                     continue
#                 break
#             else:
#                 print(f"Fetched {len(results['results'])} data fields with offset {offset}.")
#                 datafields_list.append(results['results'])
#                 if len(results['results']) < 50:
#                     print("Fetched the last batch of data fields.")
#                     break
#                 offset += 50
#                 sleep(5)  # 防止触发速率限制
#                 retry_count = 0  # 重置重试计数
#
#         except Exception as e:
#             print(f"获取数据时出错: {e}")
#             sleep(5)
#             continue
#
#     datafields_list_flat = [item for sublist in datafields_list for item in sublist]
#     datafields_df = pd.DataFrame(datafields_list_flat)
#     return datafields_df
#
#
# fundamental6 = get_datafields(s=sess, dataset_id='fundamental2')# id设置
#
# # 检查数据框是否为空且是否包含 'id' 列
# if not fundamental6.empty and 'id' in fundamental6.columns:
#     data_fields = fundamental6['id'].values
#     print(f"获取到 {len(data_fields)} 个数据字段")
#     # 写到文件里面
#     with open('data_fields.txt', 'w') as f:
#         for data_field in data_fields:
#             f.write(data_field + '\n')
#     print("数据字段已保存到 data_fields.txt")
# else:
#     print("警告：未获取到数据字段，将尝试从现有文件读取")
#     # 尝试从文件读取
#     if os.path.exists('data_fields.txt'):
#         print("从 data_fields.txt 读取数据")
#     else:
#         print("错误：data_fields.txt 文件不存在")
#         exit(1)

# 从data_field读
data_fields = []
with open('resource/data_fields.txt', 'r') as f:
    for line in f:
        #line去除换行符
        data_fields.append(line.strip())
        #换行读
# print(data_fields)


alpha_list = []
print("正在将alphas与setting封装")
for index, datafield in enumerate(data_fields, start=1):
    #print(f"正在循环第 {index} 个元素")
    #print("正在将如下alpha表达式与setting封装")
    alpha_expression = f'group_rank(({datafield}) / ts_delay({datafield}, 4),industry)'
    #print(alpha_expression)
    simulation_data = {
        "type": "REGULAR",
        "settings": {
            "instrumentType": "EQUITY",
            "region": "USA",
            "universe": "TOP3000",
            "delay": 1,
            "decay": 0,
            "neutralization": "INDUSTRY",
            "truncation": 0.08,
            "pasteurization": "ON",
            "unitHandling": "VERIFY",
            "nanHandling": "ON",
            "language": "FASTEXPR",
            "visualization": False,
        },
        "regular": alpha_expression
    }
    alpha_list.append(simulation_data)
    #print(f"there are {len(alpha_list)} Alphas to simulate")

print(f"Total: {len(alpha_list)} done.")  #First Alpha: {alpha_list[1]}")


#放入平台回测
#for alpha in alpha_list:
#    print(alpha['regular'])

sess.trust_env = False  # 禁用系统代理
os.environ['NO_PROXY'] = 'api.worldquantbrain.com'  # 白名单跳过代理
for idx, alpha in enumerate(alpha_list):
    print(f"\n===== 开始提交第 {idx+1} 个 Alpha =====")

    try:
        # 提交回测
        sim_resp = sess.post(
            "https://api.worldquantbrain.com/simulations",
            json=alpha
        )

        # 安全获取 Location（不会崩溃）
        sim_progress_url = sim_resp.headers.get("Location")

        # 如果拿不到 → 打印错误原因
        if not sim_progress_url:
            print(f"❌ 提交失败！状态码: {sim_resp.status_code}")
            print(f"服务器返回: {sim_resp.text}")
            time.sleep(20)
            continue

        print(f"✅ 提交成功，等待回测: {sim_progress_url}")

        # 等待回测完成
        max_retries = 10
        retry_count = 0
        while True:
            try:
                sim_progress_resp = sess.get(sim_progress_url)
                retry_after = sim_progress_resp.headers.get("Retry-After")
                print(f"Retry-After: {retry_after}")
                if retry_after:
                    wait_sec = float(retry_after) + 1
                    print(f"等待 {wait_sec} 秒...")
                    time.sleep(wait_sec)
                else:
                    break
            except requests.exceptions.ConnectionError as e:
                print(f"连接错误: {e}")
                retry_count += 1
                if retry_count >= max_retries:
                    print("已达到最大重试次数，放弃等待")
                    break
                print(f"等待 10 秒后重试...")
                time.sleep(10)
            except Exception as e:
                print(f"其他错误: {e}")
                break

        # 输出结果
        if 'sim_progress_resp' in locals() and sim_progress_resp:
            try:
                result = sim_progress_resp.json()
                # 捕获错误信息
                if result.get('status') == 'ERROR':
                    print(result.get('message'))
                    time.sleep(10)
                    with open('brain.txt') as f:
                        credentials = json.load(f)

                    # 从字典中提取用户名和密码
                    username, password = credentials
                    sess = requests.Session()

                    # 设置基本身份验证
                    sess.auth = HTTPBasicAuth(username, password)
                else:
                    print(f"🎉 完成！")
            except Exception as e:
                print(f"解析结果时出错: {e}")
        else:
            print("❌ 无法获取回测结果")
        # 防并发限制 + 限流
        time.sleep(20)

    except Exception as e:
        print(f"❌ 异常: {alpha.get('regular', '未知公式')} -> {e}")
        traceback.print_exc()
        time.sleep(20)