from django.core.management.base import BaseCommand
import time
import json
import re
import requests
import akshare as ak
import pandas as pd


class Command(BaseCommand):
    help = "Fetch ETF data and save to CSV file"

    def handle(self, *args, **options):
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
        end_date = "20250101"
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
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            strjs = response.text
            strjs = re.sub(r'jsonpCallback\d+\((.*)\)', r'\1', strjs, flags=re.S)
            js = json.loads(strjs)

            etf_symbols = [item['fundCode'] for item in js['pageHelp']['data']]
            etf_data = []

            for symbol in etf_symbols:
                try:
                    fund_etf_hist_em_df = ak.fund_etf_hist_em(symbol=symbol, period="daily", start_date=start_date,
                                                    end_date=end_date, adjust=adjust)
                    fund_etf_hist_em_df['ETF Symbol'] = symbol
                    etf_data.append(fund_etf_hist_em_df)
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Failed to get data for symbol {symbol}: {e}"))

            combined_df = pd.concat(etf_data)
            combined_df.to_csv(csv_file_name, index=False, encoding='utf-8-sig')
            self.stdout.write(self.style.SUCCESS(f"Data fetched and CSV file '{csv_file_name}' generated successfully"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"An error occurred: {e}"))