# app.py

import streamlit as st
from utils.pdf_processor import extract_text_from_file
from utils.llm_helper import optimize_resume

st.set_page_config(page_title="小简子呈文掌眼", page_icon="👲", layout="wide")

# ==========================================
# 0. 注入古风 CSS 样式 (核心 UI 魔法)
# ==========================================
st.markdown("""
<style>
/* 1. 全局宣纸背景色 */
.stApp {
    background-color: #F8F4E6;
}

/* 2. 顶部标题与所有二级标题换成故宫朱砂红，并强制使用楷体 */
h1, h2, h3 {
    color: #8C0F16 !important;
    font-family: "KaiTi", "STKaiti", "BiauKai", serif !important;
}

/* 3. 按钮换成朱红，增加一点立体感 */
.stButton>button {
    background-color: #8C0F16 !important;
    color: #F8F4E6 !important;
    border: 2px solid #5A080B !important;
    border-radius: 8px !important;
    font-weight: bold;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #A72126 !important;
    border-color: #8C0F16 !important;
    box-shadow: 2px 2px 8px rgba(140, 15, 22, 0.4);
}

/* 4. 输入框和上传框加一点泛黄的古风边框 */
.stTextInput>div>div>input {
    background-color: #FFFDF8 !important;
    border: 1px solid #D2B48C !important;
}
[data-testid="stFileUploadDropzone"] {
    background-color: #FFFDF8 !important;
    border: 1px dashed #D2B48C !important;
}

/* 5. 四角古风雕花窗框装饰 (纯CSS绘制) */
.ancient-corner {
    position: fixed;
    width: 120px;
    height: 120px;
    pointer-events: none; /* 防止挡住鼠标点击 */
    z-index: 999;
    opacity: 0.15; /* 低透明度，若隐若现 */
}
.top-left { top: 20px; left: 20px; border-top: 10px double #8C0F16; border-left: 10px double #8C0F16; border-top-left-radius: 15px; }
.top-right { top: 20px; right: 20px; border-top: 10px double #8C0F16; border-right: 10px double #8C0F16; border-top-right-radius: 15px; }
.bottom-left { bottom: 20px; left: 20px; border-bottom: 10px double #8C0F16; border-left: 10px double #8C0F16; border-bottom-left-radius: 15px; }
.bottom-right { bottom: 20px; right: 20px; border-bottom: 10px double #8C0F16; border-right: 10px double #8C0F16; border-bottom-right-radius: 15px; }
</style>

<div class="ancient-corner top-left"></div>
<div class="ancient-corner top-right"></div>
<div class="ancient-corner bottom-left"></div>
<div class="ancient-corner bottom-right"></div>
""", unsafe_allow_html=True)

# ==========================================
# 1. 顶部标题与形象区
# ==========================================
col_img, col_title = st.columns([1, 10])
with col_img:
    st.markdown("<h1 style='text-align: center; font-size: 65px; margin-top: 0px;'>👲</h1>", unsafe_allow_html=True) 
with col_title:
    st.title("小简子为主子掌眼呈文啦！")
    st.markdown("奴才小简子给主子请安。主子只需递上呈文，交代想去的当差去处，奴才定当为您悉心琢磨、斟酌字句。")

st.markdown("---")

# ==========================================
# 2. 中部：输入区 (左) 与 分数展示区 (右)
# ==========================================
col_input, col_score = st.columns([1.2, 1])

with col_input:
    st.header("📥 递交呈文")
    uploaded_file = st.file_uploader("1. 赏赐简历 (支持 PDF, DOCX)", type=["pdf", "docx"])
    job_title = st.text_input("2. 吩咐目标当差去处", placeholder="例如：御膳房总管、新媒体运营...")
    analyze_button = st.button("✨ 传小简子觐见阅卷", type="primary", use_container_width=True)

with col_score:
    st.header("🎯 契合度预估")
    score_placeholder = st.empty()
    score_placeholder.info("👈 主子请先在左侧吩咐，奴才才好替您估分。")

st.markdown("---")

# ==========================================
# 3. 底部：详细报告区 (全宽)
# ==========================================
st.header("📜 小简子的回话")
report_placeholder = st.empty()
report_placeholder.info("奴才的阅卷结果将呈现在此...")

# ==========================================
# 4. 核心执行逻辑
# ==========================================
if analyze_button:
    if uploaded_file is None:
        st.warning("⚠️ 主子息怒，您还没递给奴才简历呢！")
    elif not job_title.strip():
        st.warning("⚠️ 主子明鉴，奴才不知道您想去哪当差呀！")
    else:
        with st.spinner("奴才正在快马加鞭提取文字..."):
            extracted_text = extract_text_from_file(uploaded_file)
        
        if "错误" in extracted_text or "不支持" in extracted_text:
            st.error(extracted_text)
        else:
            with st.spinner("小简子正在掌灯为您连夜阅卷，主子请稍候..."):
                
                # 接收拆分好的分数和报告
                score, report = optimize_resume(extracted_text, job_title)
                
                # 在右上角渲染带有“圣旨卷轴风”边框的巨大数字
                if score.isdigit():
                    score_placeholder.markdown(
                        f"<div style='text-align: center; padding: 20px; background-color: #FFFDF8; border: 3px double #8C0F16; border-radius: 10px; box-shadow: 3px 3px 15px rgba(140,15,22,0.15);'>"
                        f"<h1 style='font-size: 100px; color: #8C0F16; margin: 0px;'>{score}<span style='font-size: 30px; color: #5A080B;'>/100</span></h1>"
                        f"</div>", 
                        unsafe_allow_html=True
                    )
                else:
                    score_placeholder.warning(f"奴才眼拙：{score}")
                
                # 在底部渲染详细的报告
                report_placeholder.markdown(report)
                
                st.success("🎉 主子，奴才查阅完毕了！")
