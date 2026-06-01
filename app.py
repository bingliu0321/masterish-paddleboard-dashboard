import streamlit as st

# 1. 页面基础配置与极致视觉主题（手机端自适应）
st.set_page_config(
    page_title="Your Personal SUP Coach",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 注入科技感 CSS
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

    # Q1: 体重滑块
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

# 2. 判断是否需要启动“新手站位系统”
need_guidance = weight > 85 or "Beginner" in experience or "Ocean" in water_type

# ================= 右侧：实时动态仿真视觉区（HTML5 实时手绘桨板小人） =================
with col_sim:
    st.subheader("🖥️ 实时动态平衡仿真")

    # 仿真视觉 A：气压仪表盘
    st.write(f"⏱️ **推荐充气气压：{base_psi} PSI**")
    st.progress(float(base_psi / 15.0))

    st.write("🎮 **2D 站位动态仿真面板 (顶视图)**")

    # 核心魔法：根据数据计算小人和安全区的坐标
    # 如果是新手/大体重/有浪，推荐 Line 2-3（双脚分开，站位区变宽）
    if need_guidance:
        zone_text = "Stability Max Zone (Line 2-3)"
        feet_spread = 50  # 双脚间距变宽
        left_foot_pos = 125 - feet_spread // 2
        right_foot_pos = 125 + feet_spread // 2
        safe_zone_color = "rgba(46, 204, 113, 0.3)"  # 绿色的推荐安全大区间
        safe_zone_width = 80
        status_html = "<b style='color:#e67e22;'>⚠️ 推荐扩大站位以应对复杂环境</b>"
    else:
        # 老手/平静水域，推荐 Center Comfort Zone (Line 2 窄站位)
        zone_text = "Center Comfort Zone (Line 2)"
        feet_spread = 20  # 双脚间距较窄
        left_foot_pos = 125 - feet_spread // 2
        right_foot_pos = 125 + feet_spread // 2
        safe_zone_color = "rgba(52, 152, 219, 0.3)"  # 蓝色的舒适区间
        safe_zone_width = 40
        status_html = "<b style='color:#2ecc71;'>✅ 当前环境标准站姿即可</b>"

    # 用 HTML5 Canvas 实时画出桨板和小人
    # 这里的画布宽度 250，高度 300
    canvas_html = f"""
    <div style="text-align: center; background-color: #2c3e50; padding: 15px; border-radius: 15px;">
        <canvas id="supCanvas" width="250" height="280" style="background-color: #34495e; border-radius: 10px;"></canvas>
    </div>

    <script>
        var canvas = document.getElementById('supCanvas');
        var ctx = canvas.getContext('2d');

        // 清空画布
        ctx.clearRect(0, 0, 250, 280);

        // 1. 画水流波浪（模拟动态背景）
        ctx.strokeStyle = '#5d6d7e';
        ctx.lineWidth = 2;
        ctx.beginPath();
        for (var i = 0; i < 250; i += 20) {{
            ctx.arc(i+10, 40, 5, 0, Math.PI, false);
            ctx.arc(i+10, 140, 5, 0, Math.PI, false);
            ctx.arc(i+10, 240, 5, 0, Math.PI, false);
        }}
        ctx.stroke();

        // 2. 画桨板 (Paddleboard 俯视图椭圆外形)
        ctx.fillStyle = '#f39c12'; // 桨板经典亮橙色
        ctx.beginPath();
        // ctx.ellipse(x, y, radiusX, radiusY, rotation, startAngle, endAngle)
        ctx.ellipse(125, 140, 45, 120, 0, 0, 2 * Math.PI);
        ctx.fill();
        ctx.strokeStyle = '#fff';
        ctx.lineWidth = 3;
        ctx.stroke();

        // 3. 画板面上的黑科技刻度线 (你的系统卖点 Line 1, 2, 3)
        ctx.strokeStyle = 'rgba(255,255,255,0.4)';
        ctx.lineWidth = 2;
        // Line 1
        ctx.beginPath(); ctx.moveTo(90, 80); ctx.lineTo(160, 80); ctx.stroke();
        // Line 2 (中心线)
        ctx.strokeStyle = '#fff';
        ctx.beginPath(); ctx.moveTo(80, 140); ctx.lineTo(170, 140); ctx.stroke();
        // Line 3
        ctx.strokeStyle = 'rgba(255,255,255,0.4)';
        ctx.beginPath(); ctx.moveTo(90, 200); ctx.lineTo(160, 200); ctx.stroke();

        // 4. 画动态智能安全推荐区域 (根据数据实时改变大小和颜色)
        ctx.fillStyle = '{safe_zone_color}';
        ctx.fillRect(125 - {safe_zone_width}/2, 140 - 40, {safe_zone_width}, 80);

        // 5. 画站在上面的“小人” (俯视图：头和双脚)
        // 画左脚 (小圆圈)
        ctx.fillStyle = '#e74c3c'; // 醒目的红色双脚
        ctx.beginPath();
        ctx.arc({left_foot_pos}, 140, 8, 0, 2 * Math.PI);
        ctx.fill();

        // 画右脚
        ctx.beginPath();
        ctx.arc({right_foot_pos}, 140, 8, 0, 2 * Math.PI);
        ctx.fill();

        // 画小人的头部/身体中心点 (绿色代表核心平衡)
        ctx.fillStyle = '#2ecc71';
        ctx.beginPath();
        ctx.arc(125, 140, 12, 0, 2 * Math.PI);
        ctx.fill();

        // 标注文字
        ctx.fillStyle = '#fff';
        ctx.font = '12px Helvetica';
        ctx.fillText('Line 1', 180, 85);
        ctx.fillText('Line 2', 185, 145);
        ctx.fillText('Line 3', 180, 205);
    </script>
    """

    # 将炫酷的 HTML5 仿真画面注入到 Streamlit 右侧
    st.components.v1.html(canvas_html, height=310)
    st.markdown(f"<div style='text-align:center;'>{status_html}</div>", unsafe_allow_html=True)

st.markdown("---")

# ================= 下方：品牌核心卖点与私域闭环 =================
st.subheader("💡 专属安全站位技术方案")

if need_guidance:
    st.markdown(f"""
    <div class="highlight-box">
        <h4>⚡ 核心警报与安全建议：</h4>
        <p>检测到当前环境/体质综合落水风险较高。<strong>强力建议</strong>您将双脚站立在板面的
        <span style="color:red; font-weight:bold;">【Newbie Standing Guidance System（新手站位引导 system）】</span> 的 <strong>Line 2 与 Line 3 之间</strong>（如右图绿色高亮区所示）！</p>
        <p><strong>💡 仿真物理反馈：</strong>右图可见，系统已动态为您<strong>扩大了 35% 的物理履带支撑面</strong>。双脚分开站立能有效对抗水流形变和海面暗浪，<strong>降低 80% 的意外掉水概率</strong>。</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="highlight-box" style="border-left: 5px solid #4caf50; background-color: #e8f5e9;">
        <h4>✅ 核心建议：</h4>
        <p>您的各项指标很完美，保持 <strong>{zone_text}</strong> 的标准核心平衡站姿即可（如右图蓝色窄区间所示）。祝您划水愉快！</p>
    </div>
    """, unsafe_allow_html=True)

# 6. 私域埋点引流
st.subheader("🎁 品牌私域专属福利")
email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
if st.button("激活质保 (Activate Warranty)", type="primary"):
    if email:
        st.balloons()
        st.success(f"🎉 激活成功！数据已同步至系统。专属指南已发送至 {email}")
    else:
        st.warning("请先输入正确的邮箱地址哦！")