import akshare as ak

# 获取汇率数据
currency_boc_safe_df = ak.currency_boc_safe()

try:
    # 将数据保存到 CSV 文件，指定编码格式为 utf-8-sig
    file_path = 'RMB历史汇率.csv'
    currency_boc_safe_df.to_csv(file_path, index=False, encoding='utf-8-sig')
    print(f"数据已成功保存到 {file_path}")
except Exception as e:
    print(f"保存文件时出错: {e}")
