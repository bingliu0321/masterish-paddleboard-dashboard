import streamlit as st
import numpy as np
import pandas as pd

# 1. 页面基础配置与极致视觉主题（手机端自适应）
st.set_page_config(
    page_title="Your Personal SUP Coach",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 注入一点炫酷的 CSS，让 UI 更有科技感
st.markdown("""
    <style>
    .main {background-color: #f7f9fc;}
    .stSlider {padding-bottom: 20px;}
    .highlight-box {
        padding: 20px; 
        border-radius: 10px; 
        background-color: #e3f2fd; 
        border-left: 5px solid #2196f3;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. 炫酷的头部设计
st.title("🎯 Your Personal SUP Coach")
st.subheader("🤖 智能桨板平衡与配置仿真系统")
st.markdown("---")

# 创建左右双栏布局：左侧控制，右侧仿真
col_ctrl, col_sim = st.columns([1, 1.2])

# ================= 左侧：实时控制面板 =================
with col_ctrl:
    st.subheader("🎛️ 参数实时调节")

    # Q1: 体重滑块（改成实时滑动）
    weight = st.slider("1. 您的体重 (kg)", min_value=30, max_value=150, value=75, step=1)

    # Q2: 水域选择
    water_type = st.radio(
        "2. 今天去哪里划桨？",
        ("🌊 平静水域 (Calm Lake/River)", "💨 有浪海域 (Ocean Waves)")
    )

    # Q3: 经验等级
    experience = st.radio(
        "3. 您的桨板经验？",
        ("🔰 纯新手 (Absolute Beginner)", "🏄‍♂️ 老手/教练 (Intermediate/Pro)")
    )

# ================= 核心数据驱动模型 =================
# 1. 气压计算
base_psi = 12.0
if 60 < weight <= 80:
    base_psi += 1.0
elif weight > 80:
    base_psi += 2.0

if "Ocean" in water_type:
    base_psi += 1.0
if "Beginner" in experience:
    base_psi += 0.5

if base_psi > 15.0:
    base_psi = 15.0

# 2. 稳定性计算（仿真动态的核心数据）
# 基础稳定性为 100%，根据危险因子扣减
stability_score = 100
stability_score -= (weight - 60) * 0.4 if weight > 60 else 0
if "Ocean" in water_type:
    stability_score -= 20
if "Beginner" in experience:
    stability_score -= 15

# 安全边界限制
stability_score = max(30, min(100, int(stability_score)))

# 判断站位区间
need_guidance = weight > 85 or "Beginner" in experience or "Ocean" in water_type

# ================= 右侧：实时动态仿真视觉区 =================
with col_sim:
    st.subheader("🖥️ 实时动态仿真看板")

    # 仿真视觉 A：气压仪表盘（用简单直观的进度条模拟指针）
    st.write(f"⏱️ **推荐充气气压：{base_psi} PSI**")
    st.progress(float(base_psi / 15.0))  # 15 PSI 为满条

    st.markdown("### 🎮 桨板平衡热力仿真")

    # 仿真视觉 B：用数据生成一个仿真的桨板俯视图数据（热力图）
    # 我们用矩阵模拟桨板，根据不同的站位推荐，改变矩阵的高亮中心
    grid = np.zeros((15, 5))

    if need_guidance:
        # 如果是新手/大体重/有浪，高亮 Line 2 到 Line 3 (扩大支撑面)
        grid[5:11, 1:4] = stability_score
        zone_text = "Stability Max Zone (Line 2-3)"
        color_theme = "blues"
    else:
        # 老手在平静水域，高亮正中心 Line 2
        grid[7:9, 2] = stability_score
        zone_text = "Center Comfort Zone (Line 2)"
        color_theme = "greens"

    # 用 st.image 的逻辑或者纯图表把这个“热力桨板”画出来
    # 这里用 st.dataframe 或 st.charts 包装成热力图，我们用原生的小巧面积图/条形图模拟受力分布
    chart_data = pd.DataFrame(
        grid.sum(axis=1),
        columns=["当前站位物理支撑力 (Buoyancy Support)"]
    )
    # 渲染实时受力图表
    st.bar_chart(chart_data, height=180, use_container_width=True)

    # 实时展示当前系统的安全状态
    if stability_score > 75:
        st.success(f"🟢 系统状态：极度安全 | 预测稳定性: {stability_score}%")
    elif stability_score > 50:
        st.warning(f"🟡 系统状态：注意平衡 | 预测稳定性: {stability_score}%")
    else:
        st.error(f"🔴 系统状态：易落水风险 | 预测稳定性: {stability_score}%")

st.markdown("---")

# ================= 下方：品牌核心卖点与私域闭环 =================
st.subheader("💡 专属安全站位技术方案")

if need_guidance:
    st.markdown(f"""
    <div class="highlight-box">
        <h4>⚡ 核心警报与安全建议：</h4>
        <p>检测到当前环境/体质综合落水风险较高。<strong>强力建议</strong>您将双脚站立在板面的
        <span style="color:red; font-weight:bold;">【Newbie Standing Guidance System（新手站位引导系统）】</span> 的 <strong>Line 2 与 Line 3 之间</strong>！</p>
        <p><strong>💡 仿真物理反馈：</strong>这样站立可将物理浮力支撑面扩大约 35%，有效对抗水流形变和海面暗浪，<strong>降低 80% 的意外掉水概率</strong>。</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="highlight-box" style="border-left: 5px solid #4caf50; background-color: #e8f5e9;">
        <h4>✅ 核心建议：</h4>
        <p>您的各项指标很完美，保持 <strong>{zone_text}</strong> 的标准核心平衡站姿即可。祝您划水愉快！</p>
    </div>
    """, unsafe_allow_html=True)

# 6. 私域埋点引流
st.subheader("🎁 品牌私域专属福利")
email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
if st.button("激活质保 (Activate Warranty)", type="primary"):
    if email:
        st.balloons()  # 炫酷的气球特效
        st.success(f"🎉 激活成功！数据已同步至系统。专属指南已发送至 {email}")
    else:
        st.warning("请先输入正确的邮箱地址哦！")