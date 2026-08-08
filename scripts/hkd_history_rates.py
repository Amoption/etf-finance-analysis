import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
from tqdm import tqdm
import time
import os
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows

# 定义起始日期和结束日期
start_date = datetime(2025, 1, 30)
end_date = datetime(2025, 4, 1)

# 初始化一个空的列表用于存储每个日期的 DataFrame
all_dfs = []

# 最大重试次数
max_retries = 3
# 请求间隔时间（秒）
request_interval = 1

# 计算总天数，用于进度条
total_days = (end_date - start_date).days + 1

# 使用 tqdm 显示进度条
for day in tqdm(range(total_days), desc="获取数据进度"):
    current_date = start_date + timedelta(days=day)
    date_str = current_date.strftime("%Y-%m-%d")
    retries = 0
    while retries < max_retries:
        try:
            # 获取指定日期的货币历史数据
            # 安全清理：API Key 已从硬编码改为环境变量读取，勿将真实 Key 提交到仓库。
            # 使用前请先设置环境变量 CURRENCYBEACON_API_KEY=<你的key>
            currency_history_df = ak.currency_history(base="HKD", date=date_str, symbols="", api_key=os.getenv("CURRENCYBEACON_API_KEY", ""))
            # 数据重塑
            pivot_df = currency_history_df.pivot_table(
                index=['date', 'base'],
                columns='currency',
                values='rates'
            ).reset_index()
            pivot_df.columns.name = None
            all_dfs.append(pivot_df)
            print(f"成功获取 {date_str} 的数据")
            break
        except Exception as e:
            retries += 1
            print(f"获取 {date_str} 的数据时出错，第 {retries} 次重试: {e}")
            time.sleep(request_interval)
    if retries == max_retries:
        print(f"获取 {date_str} 的数据失败，已达到最大重试次数。")

# 检查是否有数据
if all_dfs:
    # 获取所有数据的唯一列名
    all_columns = set()
    for df in all_dfs:
        all_columns.update(df.columns)

    # 对列名进行排序，保证顺序一致
    all_columns = sorted(all_columns)

    # 统一所有 DataFrame 的列结构
    unified_dfs = []
    for df in all_dfs:
        for col in all_columns:
            if col not in df.columns:
                df[col] = None
        df = df[all_columns]
        unified_dfs.append(df)

    # 合并所有统一列结构后的 DataFrame
    all_data = pd.concat(unified_dfs, ignore_index=True)

    # 定义要保存的 Excel 文件路径
    excel_file_path = 'hkd_historical_exchange_rates.xlsx'

    try:
        # 尝试加载现有的 Excel 文件
        book = load_workbook(excel_file_path)
        sheet = book.active

        # 获取现有数据的行数
        startrow = sheet.max_row
        if startrow == 1 and len(sheet[1]) == 1 and sheet[1][0].value is None:
            startrow = 0

        # 如果是第一行（没有数据），写入表头
        if startrow == 0:
            for r_idx, row in enumerate(dataframe_to_rows(all_data, index=False, header=True), 1):
                for c_idx, value in enumerate(row, 1):
                    sheet.cell(row=r_idx, column=c_idx, value=value)
        else:
            # 追加数据，不写入表头
            for r_idx, row in enumerate(dataframe_to_rows(all_data, index=False, header=False), startrow + 1):
                for c_idx, value in enumerate(row, 1):
                    sheet.cell(row=r_idx, column=c_idx, value=value)

        book.save(excel_file_path)
        print(f"数据已成功追加到 {excel_file_path}")
    except FileNotFoundError:
        # 如果文件不存在，则从头开始写入
        all_data.to_excel(excel_file_path, index=False)
        print(f"数据已成功保存到 {excel_file_path}")
else:
    print("未获取到有效数据，无法保存到 Excel 文件。")