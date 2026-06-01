import streamlit as st

# 1. 页面基础配置
st.set_page_config(
    page_title="Your Personal SUP Coach",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 2. 注入针对手机优化的科技感样式
st.markdown("""
    <style>
    .main {background-color: #0e1117;}
    h1, h2, h3, label, p {color: #ffffff !important;}
    .stSlider {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 15px;
    }
    div[role="radiogroup"] {
        background-color: #1e293b;
        padding: 12px;
        border-radius: 12px;
        margin-bottom: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 原生简洁标题
st.title("Your Personal SUP Coach")
st.caption("🚀 智能桨板平衡与安全站位仿真系统")
st.markdown("---")

# ================= 🎛️ 物理参数输入面板 =================
st.subheader("🎛️ 物理参数输入 (Controls)")

weight = st.slider("1. 您的体重 / Weight (kg)", min_value=30, max_value=150, value=75, step=1)

water_type = st.radio(
    "2. 今天去哪里划桨？ / Environment",
    ("🌊 平静水域 (Calm Lake)", "💨 有浪海域 (Ocean Waves)")
)

experience = st.radio(
    "3. 您的桨板经验？ / Experience",
    ("🔰 纯新手 (Beginner)", "🏄‍♂️ 老手/教练 (Pro)")
)

# ================= 🧠 数据驱动核心算法 =================
base_psi = 12.0
if 60 < weight <= 80:
    base_psi += 1.0
elif weight > 80:
    base_psi += 2.0
if "Ocean" in water_type: base_psi += 1.0
if "Beginner" in experience: base_psi += 0.5
if base_psi > 15.0: base_psi = 15.0

need_guidance = weight > 85 or "Beginner" in experience or "Ocean" in water_type

st.markdown("---")

# ================= 🖥️ 实时仿真动态视觉区 =================
st.subheader("🖥️ 实时平衡动态仿真 (Live View)")

# 推荐气压显示
st.metric(label="推荐充气气压 (Recommended Pressure)", value=f"{base_psi} PSI")
st.progress(float(base_psi / 15.0))

# 核心联动：根据滑块和单选框，动态计算小人双脚的位置
if need_guidance:
    # 风险高，开启【新手站位引导】，双脚大跨度张开
    left_foot_x = 110
    right_foot_x = 190
    safe_zone_width = 110
    safe_zone_color = "#10b981"  # 安全绿
    safe_zone_opacity = "0.25"
    status_text = "⚠️ 智能仿真提示：当前环境落水风险较高，系统已自动拓宽安全站位（Line 2-3 大跨步）"
    status_color = "#ff9800"
else:
    # 状态安全，双脚并拢靠在中心线
    left_foot_x = 132
    right_foot_x = 168
    safe_zone_width = 50
    safe_zone_color = "#3b82f6"  # 科技蓝
    safe_zone_opacity = "0.3"
    status_text = "✅ 智能仿真提示：当前状态安全，保持标准并拢窄站姿"
    status_color = "#4caf50"

# 使用 HTML5 原生 SVG 绘图（0外部依赖，手机秒开，绝对不卡死）
svg_html = f"""
<div style="text-align: center; background-color: #111827; padding: 20px; border-radius: 16px; border: 2px solid #3b82f6; margin-bottom: 10px;">
    <svg width="100%" height="220" viewBox="0 0 300 220" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="boardGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" style="stop-color:#ea580c;stop-opacity:1" />
                <stop offset="50%" style="stop-color:#f97316;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#ea580c;stop-opacity:1" />
            </linearGradient>
            <linearGradient id="bodyGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" style="stop-color:#60a5fa" />
                <stop offset="100%" style="stop-color:#2563eb" />
            </linearGradient>
        </defs>

        <path d="M 10 25 Q 40 15, 70 25 T 130 25 T 190 25 T 250 25 T 290 25" fill="none" stroke="#1e293b" stroke-width="2"/>
        <path d="M 10 195 Q 40 185, 70 195 T 130 195 T 190 195 T 250 195 T 290 195" fill="none" stroke="#1e293b" stroke-width="2"/>

        <ellipse cx="150" cy="110" rx="130" ry="45" fill="url(#boardGrad)" stroke="#ffffff" stroke-width="3" />

        <path d="M 150 68 L 150 152" stroke="#ffffff" stroke-width="2.5"/>
        <text x="136" y="60" fill="#ffffff" font-size="11" font-weight="bold">Line 2</text>

        <path d="M 95 80 L 95 140" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" stroke-dasharray="4"/>
        <path d="M 205 80 L 205 140" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" stroke-dasharray="4"/>

        <rect x="{150 - safe_zone_width / 2}" y="73" width="{safe_zone_width}" height="74" fill="{safe_zone_color}" fill-opacity="{safe_zone_opacity}" rx="6" />

        <ellipse cx="150" cy="110" rx="22" ry="12" fill="url(#bodyGrad)" />
        <circle cx="150" cy="110" r="9" fill="#10b981" stroke="#ffffff" stroke-width="1.5"/>

        <rect x="{left_foot_x - 7}" y="102" width="14" height="16" rx="4" fill="#ef4444" stroke="#ffffff" stroke-width="1" />
        <circle cx="{left_foot_x}" cy="106" r="2" fill="#ffffff" />

        <rect x="{right_foot_x - 7}" y="102" width="14" height="16" rx="4" fill="#ef4444" stroke="#ffffff" stroke-width="1" />
        <circle cx="{right_foot_x}" cy="106" r="2" fill="#ffffff" />
    </svg>
</div>
"""

# 渲染图形
st.components.v1.html(svg_html, height=235)

# 动态状态提示
st.markdown(
    f"<p style='text-align:center; color:{status_color}; font-weight:bold; font-size:0.95rem; margin-bottom:20px;'>{status_text}</p>",
    unsafe_allow_html=True)
st.markdown("---")

# ================= 💡 专属建议与私域闭环 =================
st.subheader("💡 专属安全站位技术方案")
if need_guidance:
    st.markdown(f"""
    <div style="padding:15px; border-radius:12px; background-color:#1e293b; border-left:5px solid #f97316;">
        <h4 style="color:#f97316 !important; margin-top:0;">⚡ 智能站位核心建议：</h4>
        <p style="font-size:0.9rem;">综合评估落水风险较高。<strong>强烈建议</strong>您将双脚站在板面 <span style="color:#f97316; font-weight:bold;">【Newbie Standing Guidance System】</span> 的 <strong>Line 2 与 Line 3 之间</strong>。</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div style="padding:15px; border-radius:12px; background-color:#1e293b; border-left:5px solid #4caf50;">
        <h4 style="color:#4caf50 !important; margin-top:0;">✅ 平衡系统提示：</h4>
        <p style="font-size:0.9rem; margin-bottom:0;">您的各项指标很完美，保持中心线（Line 2）高效窄站姿即可。</p>
    </div>
    """, unsafe_allow_html=True)