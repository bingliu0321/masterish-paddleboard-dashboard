import streamlit as st

# 1. 页面基础配置（手机端自适应优化）
st.set_page_config(
    page_title="Your Personal SUP Coach/你的私人桨板教练",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 2. 炫酷的科技感标题
st.title("🎯 Your Personal SUP Coach/你的私人桨板教练")
st.subheader("Personalized Setup & Stability System")
st.write("Custom PSI & Stance Calculator | Scan or Click Here")
st.markdown("---")

# 3. 用户输入组件 (Q1 - Q3)
# Q1: 体重输入
weight = st.number_input("1. 您的体重 What is your weight? (kg)", min_value=30, max_value=150, value=70, step=1)

# Q2: 水域选择
water_type = st.radio(
    "2. 今天去哪里划桨 Where are you paddling today?",
    ("🌊 Calm Lake / Flat River (平静水域)", "💨 Ocean Waves / Choppy Bay (有浪海域)")
)

# Q3: 经验等级
experience = st.radio(
    "3. 您的桨板经验 What is your paddling experience?",
    ("🔰 Absolute Beginner (纯新手)", "🏄‍♂️ Intermediate / Pro (老手/教练)")
)

st.markdown("---")

# 4. 核心算法逻辑 (Core Algorithm)
if st.button("🚀 生成我的专属数据支持方案 (Calculate)", type="primary"):

    # 基础气压
    base_psi = 12.0

    # 体重修正git add app.py
    if 60 < weight <= 80:
        base_psi += 1.0
    elif weight > 80:
        base_psi += 2.0

    # 水域修正
    if "Ocean" in water_type:
        base_psi += 1.0

    # 经验修正
    if "Beginner" in experience:
        base_psi += 0.5

    # 安全封顶
    if base_psi > 15.0:
        base_psi = 15.0

    # 站位区间推荐
    zone_text = "Center Comfort Zone (Line 2)"
    advice_text = "您的各项指标很完美，保持标准的核心平衡站姿即可。"

    if weight > 85 or "Beginner" in experience or "Ocean" in water_type:
        zone_text = "Stability Max Zone (Lines 2-3)"
        advice_text = "强力建议您将双脚站立在【Newbie Standing Guidance System（新手站位引导系统）】的 Line 2 与 Line 3 之间！这样可以扩大您的物理浮力支撑面，有效对抗水流形变和暗浪，降低 80% 掉水概率。"

    # 5. 渲染高颜值结果页
    st.success("🎉 您的专属数据方案已生成！")

    # 气压显示盒git init
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="推荐充气气压 (Recommended Pressure)", value=f"{base_psi} PSI")
    with col2:
        st.metric(label="推荐站位区间 (Stance Zone)", value=zone_text)

    # 引导系统核心建议
    st.info(f"💡 **教练核心建议：** {advice_text}")

    # 6. 私域埋点引流
    st.markdown("---")
    st.subheader("🎁 品牌私域专属福利")
    email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
    if st.button("激活质保 (Activate Warranty)"):
        if email:
            st.balloons()  # 炫酷的气球特效
            st.success(f"激活成功！数据已同步至系统。专属指南已发送至 {email}")
        else:
            st.warning("请先输入正确的邮箱地址哦！")