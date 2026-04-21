# hardware-ux-analytics
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 基于真实工业硬件项目的用户体验数据分析与产品优化工具，专为智能硬件产品导入与toB产品运营场景设计。

## 📖 项目背景
在主导「智启矿山全固废AI喷浆支护体系」和「科技助农智能硬件产业化」两个国家级项目时，我发现传统硬件产品往往重功能、轻体验，导致产品落地后故障率高、用户学习成本高、问题闭环效率低。

因此，我开发了这套工具，**通过数据驱动的方式，从产品导入阶段就识别用户痛点与质量风险，推动产品持续优化**。

## 🚀 核心功能
- **多源数据整合**：统一处理用户反馈、产品故障、运行日志等多维度数据
- **自动化数据清洗**：自动处理缺失值、异常值和重复数据，保证分析准确性
- **多维度可视化分析**：生成用户反馈分布、故障趋势、部件故障统计等图表
- **用户反馈智能分析**：基于TF-IDF和K-Means算法，提取高频关键词并对反馈进行聚类
- **产品优化建议生成**：基于数据分析结果，自动生成硬件、软件、服务等方面的可落地优化建议

## 🛠️ 技术栈
- **数据处理**：`Pandas`、`NumPy`
- **数据可视化**：`Matplotlib`、`Seaborn`
- **文本分析**：`Scikit-learn`（TF-IDF、K-Means）
- **开发语言**：Python 3.9+

## 📊 如何运行
1.  **安装依赖**
    ```bash
    pip install -r requirements.txt
