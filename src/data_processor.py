import pandas as pd
import numpy as np
from datetime import datetime

class DataProcessor:
    """数据处理类：负责加载和清洗用户反馈与产品故障数据"""
    
    def __init__(self, feedback_path, faults_path):
        self.feedback_path = feedback_path
        self.faults_path = faults_path
        self.feedback_df = None
        self.faults_df = None
    
    def load_data(self):
        """加载数据并进行基础清洗"""
        # 加载用户反馈数据
        self.feedback_df = pd.read_csv(self.feedback_path)
        self.feedback_df['date'] = pd.to_datetime(self.feedback_df['date'])
        self.feedback_df['month'] = self.feedback_df['date'].dt.to_period('M')
        
        # 加载产品故障数据
        self.faults_df = pd.read_csv(self.faults_path)
        self.faults_df['occur_time'] = pd.to_datetime(self.faults_df['occur_time'])
        self.faults_df['month'] = self.faults_df['occur_time'].dt.to_period('M')
        
        print(f"✅ 数据加载完成：用户反馈 {len(self.feedback_df)} 条，产品故障 {len(self.faults_df)} 条")
        return self
    
    def get_feedback_by_type(self, feedback_type):
        """按反馈类型筛选数据"""
        return self.feedback_df[self.feedback_df['type'] == feedback_type]
    
    def get_faults_by_component(self, component):
        """按故障部件筛选数据"""
        return self.faults_df[self.faults_df['component'] == component]
    
    def calculate_fault_rate(self):
        """计算产品故障率"""
        total_devices = 1000  # 模拟总设备数
        fault_count = len(self.faults_df)
        fault_rate = (fault_count / total_devices) * 100
        return round(fault_rate, 2)
