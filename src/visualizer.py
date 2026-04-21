import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class Visualizer:
    """数据可视化类：生成各类用户体验与产品质量图表"""
    
    def __init__(self, save_path='output/'):
        self.save_path = save_path
        sns.set_style("whitegrid")
        plt.rcParams['font.sans-serif'] = ['SimHei']  # 解决中文显示问题
        plt.rcParams['axes.unicode_minus'] = False
    
    def plot_feedback_distribution(self, feedback_df):
        """绘制用户反馈类型分布饼图"""
        feedback_counts = feedback_df['type'].value_counts()
        
        plt.figure(figsize=(10, 6))
        plt.pie(feedback_counts.values, labels=feedback_counts.index, autopct='%1.1f%%', startangle=90)
        plt.title('用户反馈类型分布', fontsize=14)
        plt.axis('equal')
        plt.savefig(f'{self.save_path}feedback_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ 用户反馈分布图已生成")
    
    def plot_fault_trend(self, faults_df):
        """绘制月度故障趋势图"""
        monthly_faults = faults_df.groupby('month').size().reset_index(name='count')
        monthly_faults['month'] = monthly_faults['month'].astype(str)
        
        plt.figure(figsize=(12, 6))
        sns.lineplot(x='month', y='count', data=monthly_faults, marker='o', linewidth=2.5)
        plt.title('月度产品故障趋势', fontsize=14)
        plt.xlabel('月份', fontsize=12)
        plt.ylabel('故障数量', fontsize=12)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f'{self.save_path}fault_trend.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ 月度故障趋势图已生成")
    
    def plot_component_faults(self, faults_df):
        """绘制各部件故障数量柱状图"""
        component_faults = faults_df['component'].value_counts().reset_index(name='count')
        
        plt.figure(figsize=(12, 6))
        sns.barplot(x='count', y='component', data=component_faults, palette='viridis')
        plt.title('各部件故障数量统计', fontsize=14)
        plt.xlabel('故障数量', fontsize=12)
        plt.ylabel('部件名称', fontsize=12)
        plt.tight_layout()
        plt.savefig(f'{self.save_path}component_faults.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("✅ 部件故障统计图已生成")
