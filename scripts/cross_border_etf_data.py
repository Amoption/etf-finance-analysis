import time
import json
import re
import requests
import akshare as ak
import pandas as pd


def main():
    headers = {
        "Accept": "*/*",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
        "Pragma": "no-cache",
        "Referer": "https://www.sse.com.cn/",
        "Sec-Fetch-Dest": "script",
        "Sec-Fetch-Mode": "no-cors",
        "Sec-Fetch-Site": "same-site",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
        "sec-ch-ua": "\"Microsoft Edge\";v=\"131\", \"Chromium\";v=\"131\", \"Not_A Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\""
    }
    url = "https://query.sse.com.cn/commonSoaQuery.do"
    page_size = 100
    json_call_back = "jsonpCallback41862584"
    start_date = "20000101"
    end_date = "20250331"
    adjust = "hfq"
    csv_file_name = "ETF_data.csv"

    try:
        params = {
            "jsonCallBack": json_call_back,
            "isPagination": "true",
            "pageHelp.pageSize": page_size,
            "pageHelp.pageNo": "1",
            "pageHelp.beginPage": "1",
            "pageHelp.cacheSize": "1",
            "pageHelp.endPage": "1",
            "pagecache": "false",
            "sqlId": "FUND_LIST",
            "fundType": "00",
            "subClass": "33",
            "_": int(time.time() * 1000)
        }
        # 发起请求
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # 检查请求是否成功
        # 取回数据
        strjs = response.text
        # print(strjs)
        # 去除不要的字符，变成字符型的 json
        strjs = re.sub(r'jsonpCallback\d+\((.*)\)', r'\1', strjs, flags=re.S)
        js = json.loads(strjs)  # 将字符串转换为字典
        results = js.get('result', [])
        fund_code_sec_name_dict = {}
        for item in results:
            fund_code = item.get('fundCode')
            sec_name_full = item.get('secNameFull')
            fund_code_sec_name_dict[fund_code] = sec_name_full

        # 提取出所有的基金代码
        etf_symbols = []
        for i in js['pageHelp']['data']:
            etf_symbols.append(i['fundCode'])

        # 存储多个 ETF 的数据
        etf_data = []

        # 遍历每个 ETF 代码，获取历史数据
        for symbol in etf_symbols:
            try:
                fund_etf_hist_em_df = ak.fund_etf_hist_em(symbol=symbol, period="daily", start_date=start_date,
                                                          end_date=end_date, adjust=adjust)
                # 给数据添加一列，标记是哪个 ETF 的数据
                fund_etf_hist_em_df['ETF Symbol'] = symbol
                # 添加基金简称列
                fund_etf_hist_em_df['ETF Name'] = fund_code_sec_name_dict.get(symbol, '')
                etf_data.append(fund_etf_hist_em_df)
            except Exception as e:
                print(f"Failed to get data for symbol {symbol}: {e}")

        # 将多个 ETF 的数据合并为一个 DataFrame
        combined_df = pd.concat(etf_data)

        # 将数据写入 CSV 文件，并指定编码为 utf-8-sig
        combined_df.to_csv(csv_file_name, index=False, encoding='utf-8-sig')
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == '__main__':
    main()