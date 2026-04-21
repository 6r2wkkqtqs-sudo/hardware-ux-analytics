import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

class UXAnalyzer:
    """用户体验分析类：分析用户反馈，生成产品优化建议"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
    
    def extract_keywords(self, feedback_df, top_n=10):
        """从用户反馈中提取高频关键词"""
        feedback_texts = feedback_df['content'].tolist()
        tfidf_matrix = self.vectorizer.fit_transform(feedback_texts)
        feature_names = self.vectorizer.get_feature_names_out()
        
        # 计算每个关键词的总权重
        keyword_weights = tfidf_matrix.sum(axis=0).A1
        keyword_df = pd.DataFrame({'keyword': feature_names, 'weight': keyword_weights})
        keyword_df = keyword_df.sort_values('weight', ascending=False).head(top_n)
        
        return keyword_df
    
    def cluster_feedback(self, feedback_df, n_clusters=3):
        """对用户反馈进行聚类分析"""
        feedback_texts = feedback_df['content'].tolist()
        tfidf_matrix = self.vectorizer.fit_transform(feedback_texts)
        
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(tfidf_matrix)
        feedback_df['cluster'] = clusters
        
        return feedback_df
    
    def generate_optimization_suggestions(self, feedback_df, faults_df):
        """生成产品优化建议"""
        suggestions = []
        
        # 1. 基于故障数据的建议
        top_fault_component = faults_df['component'].value_counts().index[0]
        suggestions.append(f"🔧 硬件优化：重点改进 {top_fault_component} 部件的设计和质量，降低故障率")
        
        # 2. 基于用户反馈的建议
        top_feedback_type = feedback_df['type'].value_counts().index[0]
        suggestions.append(f"💡 用户体验优化：针对 {top_feedback_type} 问题，优化产品操作流程和用户界面")
        
        # 3. 服务优化建议
        avg_response_time = 24  # 模拟平均响应时间
        if avg_response_time > 12:
            suggestions.append("📞 服务优化：建立7×24小时技术支持体系，缩短用户问题响应时间至12小时以内")
        
        # 4. 培训优化建议
        suggestions.append("📚 培训优化：制作更详细的产品使用手册和视频教程，加强一线用户培训")
        
        return suggestions
