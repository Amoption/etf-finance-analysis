# ETFapp — ETF 金融数据分析与 AI 预测平台

<div align="center">

**基于 Django + TensorFlow LSTM 的全栈金融数据分析系统**
覆盖 ETF 行情分析、网格交易策略回测、汇率联动分析与 AI 价格预测

![Django](https://img.shields.io/badge/Django-3.2-green)
![Python](https://img.shields.io/badge/Python-3.8--3.10-blue)
![TensorFlow](https://img.shields.io/badge/AI-TensorFlow%20LSTM-orange)
![SQLite](https://img.shields.io/badge/DB-SQLite-lightgrey)

</div>

---

## 📌 项目简介

一个面向 **ETF（交易型开放式指数基金）** 的金融数据分析与 AI 预测平台。系统内置 2012–2026 年 A 股 ETF 历史行情与全球主要货币汇率数据，提供行情可视化、量化策略回测、汇率联动分析、LSTM 神经网络预测四大能力，全部通过 Web 界面操作。

本项目由个人独立开发，前后端均由一人完成。

---

## 💡 项目亮点

- **全栈独立开发**：从数据抓取、数据建模、算法设计到 Web 前端全部独立完成，是一个可完整运行、开箱即用的金融分析系统
- **金融 × AI 交叉**：将量化交易策略、汇率联动分析与 LSTM 神经网络预测结合，构建"行情 — 汇率 — 换手率"多维分析框架
- **真实大规模数据**：内置 2012–2026 年 A 股 ETF 行情（4 万+ 条）与 230+ 种货币汇率数据，clone 后即可直接体验
- **多策略回测体系**：网格交易 / 双 ETF 对冲 / 分段汇率调整等多种策略的可视化回测与对比
- **预测-真实对照**：AI 预测结果与数据库真实数据同图对比，直观评估模型效果

---

## ✨ 功能特性

### 📊 行情分析
- **ETF 行情查询**：2012–2026 年 ETF 历史行情分页查询（开/收/高/低、成交量、成交额、涨跌幅、换手率）
- **价格走势图**：任意 ETF + 任意时间段的收盘价折线图
- **ETF 信息库**：symbol / 名称 / 关联货币代码 映射

### 📈 量化策略回测
- **网格交易策略**：按涨跌幅/换手率阈值进行网格买卖回测
- **双 ETF 对冲策略**：综合指标选标的 + 双标的网格对冲回测
- **分段汇率调整**：按 3 个月分段将汇率变动叠加到组合净值

### 🔗 关联性分析
- ETF 涨跌幅 × 汇率波动 相关系数
- ETF 换手率 × 涨跌幅 相关系数
- 综合选股指标 = 汇率相关系数 × 换手率相关系数 + 平均汇率 × 平均换手率

### 🤖 AI 预测
- **LSTM 预测 ETF 涨跌幅 + 换手率**（未来 N 天）
- **LSTM 预测港币汇率**，并与数据库真实数据对比评估
- 预测结果结合汇率、换手率关联性，计算**调整后涨跌幅**

### 💱 汇率模块
- **人民币汇率**：25 种货币对人民币的走势图（分组显示）
- **港币基准汇率**：约 230 种货币（含 XAU 黄金、BTC/ETH 等）按年份查询

---

## 🛠 技术栈

| 层次 | 技术 |
|------|------|
| 后端 | Django 3.2 · Django REST Framework |
| 数据 | SQLite（17MB 内置行情数据）· Pandas · NumPy |
| AI | TensorFlow / Keras（LSTM）· scikit-learn · scipy |
| 前端 | Bootstrap 5 · Chart.js · Plotly · jQuery |
| 数据源 | akshare（东方财富）· 上交所 API · 国家外汇管理局 |

---

## 🚀 快速开始

```bash
# 1. 克隆仓库
git clone <repo-url>
cd ETFapp

# 2. 创建虚拟环境（Python 3.8~3.10）
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. 安装依赖
pip install -r requirements.txt

# 4. 启动（数据库已内置完整行情数据，无需 migrate）
python manage.py runserver
```

浏览器打开 **http://127.0.0.1:8000** 即可使用。

> 局域网访问：`python manage.py runserver 0.0.0.0:8000`，并设置环境变量 `DJANGO_ALLOWED_HOSTS='*'`。

---

## 🗺 功能页面

| 路由 | 功能 |
|------|------|
| `/` | 首页入口 |
| `/ETF/etf_data/` | ETF 行情数据分页查询 |
| `/ETF/etf_price_chart/` | ETF 价格走势图 |
| `/fxfx/` | 综合策略分析首页 |
| `/fxfx/etf_graid/` `/etf_graid2/` `/etf_graid3/` | 网格交易 / 双ETF对冲 / 增强网格 策略回测 |
| `/fxfx/etf_ai/` | ETF AI 预测 |
| `/fxfx/etf2_ai/` | 涨跌幅-换手率 AI 预测 |
| `/Ex/Exyuan/` | 人民币汇率走势图 |
| `/Exhkd/` | 港币汇率查询 |
| `/Exhkd/predict_Ex_hkd/` | 汇率 AI 预测 |
| `/predict/` | 预测数据页 |
| `/admin/` | Django 管理后台 |

---

## 📁 目录结构

```
ETFapp/
├── manage.py                 # Django 管理入口
├── ETFapp/                   # 项目配置（settings / urls）
├── ETF/                      # ETF 行情数据模块
├── ExRate/                   # 人民币汇率模块
├── ExHkd/                    # 港币汇率模块
├── fxfx/                     # 核心分析模块（策略 / 关联分析 / AI 预测）
├── jqstudy/                  # 预测入口
├── templates/                # 页面模板
├── static/                   # 静态资源（CSS/JS/CSV 数据）
├── scripts/                  # 数据抓取脚本（akshare / 上交所）
├── db.sqlite3                # 内置完整行情数据
├── requirements.txt
└── README.md
```

---

## ⚙️ 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `DJANGO_SECRET_KEY` | 本地开发密钥 | 生产环境务必设置 |
| `DJANGO_DEBUG` | `True` | 生产环境设为 `False` |
| `DJANGO_ALLOWED_HOSTS` | 空（本地） | 逗号分隔域名，或 `*` 允许全部 |
| `CURRENCYBEACON_API_KEY` | 空 | 港币历史汇率抓取所需的 API Key（脚本使用） |

---

## 📝 版权与说明

- 内置行情数据来自公开数据源（akshare / 上交所 / 国家外汇管理局），仅供学习研究使用。
- 一切数据与分析结果**不构成任何投资建议**。

---

**作者**：amoption
**技术栈关键词**：Django · REST Framework · TensorFlow LSTM · 量化回测 · 数据分析 · 数据可视化
