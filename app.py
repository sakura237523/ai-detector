import streamlit as st
import jieba.posseg as pseg

# 1. 网页标题
st.title("AI网络文学特征探测器 1.0")
st.write("请输入一段小说文本，系统将自动分析其'具身细节'特征。")

# 2. 弄个输入框让评委/用户粘贴文本
text_input = st.text_area("在此粘贴小说段落：", height=200)

# 3. 弄个按钮
if st.button("开始检测"):
    if text_input:
        # 你的核心分析逻辑放这里
        words = pseg.cut(text_input)
        adj_count = 0
        verb_count = 0
        for word, flag in words:
            if flag.startswith('a'): # 形容词
                adj_count += 1
            elif flag.startswith('v'): # 动词
                verb_count += 1
        
        # 算个比例
        if verb_count > 0:
            ratio = adj_count / verb_count
        else:
            ratio = 0
            
        # 4. 把结果展示在网页上
        st.write("---")
        st.write(f"分析结果：形容词数量 {adj_count} 个，动词数量 {verb_count} 个。")
        st.write(f"情感形容词/具身动作 比率：**{ratio:.2f}**")
        
        # 5. 给个结论
        if ratio > 0.8: 
            st.error("警告：该文本具有明显的【AI形容词依赖】特征，具身细节较少。")
        else:
            st.success("结论：该文本具身动作丰富，更接近【人类作家】创作特征。")