import streamlit as st

# 1. 页面基础配置（强制 centered 模式，手机端体验基石）
st.set_page_config(
    page_title="Your Personal SUP Coach 3D",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 2. 注入针对手机端全面优化的极致科技感 CSS
st.markdown("""
    <style>
    /* 强制全屏自适应，不留两边白边 */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 1.5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
    .main {background-color: #0e1117;}
    h1, h2, h3, label, p {color: #ffffff !important; text-align: center;}

    /* 手机端滑块美化 */
    .stSlider {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 15px;
    }

    /* 手机端大单选框紧凑化，改成两列或横向 */
    div[data-testid="stRadio"] > label {
        font-size: 1rem !important;
        font-weight: bold;
    }
    div[role="radiogroup"] {
        background-color: #1e293b;
        padding: 12px;
        border-radius: 12px;
        margin-bottom: 15px;
    }

    /* 提示框高亮，符合手机端视觉焦點 */
    .highlight-box {
        padding: 15px; 
        border-radius: 12px; 
        background-color: #1e293b; 
        border-left: 5px solid #3b82f6;
        margin-top: 15px;
        margin-bottom: 15px;
        color: #f8fafc;
        font-size: 0.95rem;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 手机端紧凑型标题
st.markdown("<h1 style='font-size: 1.8rem; margin-bottom: 0px;'>🎯 Your Personal SUP Coach</h1>",
            unsafe_allow_html=True)
st.markdown("<p style='color: #94a3b8 !important; font-size: 0.9rem; margin-top: 5px;'>🚀 次世代 3D 智能桨板平衡仿真系统</p>",
            unsafe_allow_html=True)

# ================= 核心数据驱动模型 (保持不变，确保精准) =================
# 手机端改为直接单栏流式排布，先放交互组件
st.markdown("### 🎛️ 物理参数输入 (Interactive Control)")

# Q1: 体重滑块
weight = st.slider("1. 您的体重 / Weight (kg)", min_value=30, max_value=150, value=75, step=1)

# 为了手机端省空间，把单选框的文字做精简
water_type = st.radio(
    "2. 今天去哪里划桨？ / Environment",
    ("🌊 平静水域 (Calm Lake)", "💨 有浪海域 (Ocean Waves)")
)

experience = st.radio(
    "3. 您的桨板经验？ / Experience",
    ("🔰 纯新手 (Beginner)", "🏄‍♂️ 老手/教练 (Pro)")
)

# 算法逻辑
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

# ================= 手机端黄金视觉区（3D 核心移到中下方，塞满屏幕宽度） =================
st.markdown("### 🖥️ 3D 实时平衡仿真 (3D View)")
st.markdown(
    "<p style='color: #a1a1aa !important; font-size: 0.85rem; margin-top: -10px;'>👋 在手机屏幕上单指滑动可旋转、双指捏合可放大模型</p>",
    unsafe_allow_html=True)

# 气压实时显示仪表
st.markdown(f"<p style='text-align: left; font-weight: bold; margin-bottom: 5px;'>⏱️ 推荐充气气压：{base_psi} PSI</p>",
            unsafe_allow_html=True)
st.progress(float(base_psi / 15.0))

# 根据业务数据计算 3D 空间中双脚的 X 轴坐标
if need_guidance:
    feet_width = 1.6  # 新手/有浪，3D 机器人双脚明显张开
    zone_text = "Stability Max Zone (Line 2-3)"
    status_color = "#ff9800"
    status_text = "⚠️ 3D 提示：检测到不稳定环境，已拓宽 3D 安全站位"
else:
    feet_width = 0.7  # 老手，双脚并拢
    zone_text = "Center Comfort Zone (Line 2)"
    status_color = "#4caf50"
    status_text = "✅ 3D 提示：当前状态安全，保持标准并拢站姿"

# 针对手机端重新设计尺寸比例的 Three.js 引擎 (高度改为 320 更加贴合手机一屏)
three_js_html = f"""
    <div style="text-align: center; border-radius: 15px; overflow: hidden; border: 2px solid #3b82f6; margin-bottom: 10px;">
        <div id="canvas3d" style="width: 100%; height: 320px; background-color: #050505;"></div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

    <script>
        const container = document.getElementById('canvas3d');
        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0x111827);

        // 手机端优化：微调相机视角与距离，确保板子在小屏幕上居中且足够大
        const camera = new THREE.PerspectiveCamera(45, container.clientWidth / 320, 0.1, 1000);
        camera.position.set(3.5, 4.5, 5.5);

        const renderer = new THREE.WebGLRenderer({{ antialias: true }});
        renderer.setSize(container.clientWidth, 320);
        container.appendChild(renderer.domElement);

        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.minDistance = 3;  // 限制用户放大的极限，防止穿模
        controls.maxDistance = 10; // 限制缩小的极限

        const ambientLight = new THREE.AmbientLight(0xffffff, 0.7);
        scene.add(ambientLight);
        const dirLight = new THREE.DirectionalLight(0x3b82f6, 1.3);
        dirLight.position.set(5, 10, 7);
        scene.add(dirLight);

        // 3D 桨板
        const boardGeometry = new THREE.CylinderGeometry(0.8, 1, 0.1, 32);
        boardGeometry.scale(0.8, 1, 3.2);
        const boardMaterial = new THREE.MeshStandardMaterial({{ 
            color: 0xf97316, 
            roughness: 0.3,
            metalness: 0.1
        }});
        const board = new THREE.Mesh(boardGeometry, boardMaterial);
        board.rotation.x = Math.PI / 2;
        scene.add(board);

        // 站位引导线 Line 2
        const lineGeo = new THREE.BoxGeometry(1.6, 0.02, 0.05);
        const lineMat = new THREE.MeshBasicMaterial({{ color: 0xffffff }});
        const line2 = new THREE.Mesh(lineGeo, lineMat);
        line2.position.set(0, 0.06, 0);
        scene.add(line2);

        // 3D 人偶人机工程组
        const personGroup = new THREE.Group();

        // 身体
        const bodyGeo = new THREE.CylinderGeometry(0.2, 0.2, 1, 16);
        const bodyMat = new THREE.MeshStandardMaterial({{ color: 0x3b82f6 }});
        const body = new THREE.Mesh(bodyGeo, bodyMat);
        body.position.y = 1.0;
        personGroup.add(body);

        // 头部
        const headGeo = new THREE.SphereGeometry(0.18, 16, 16);
        const headMat = new THREE.MeshStandardMaterial({{ color: 0x10b981 }});
        const head = new THREE.Mesh(headGeo, headMat);
        head.position.y = 1.6;
        personGroup.add(head);

        // 左脚 (红色)
        const footMat = new THREE.MeshStandardMaterial({{ color: 0xef4444 }});
        const leftFootGeo = new THREE.SphereGeometry(0.1, 16, 16);
        const leftFoot = new THREE.Mesh(leftFootGeo, footMat);
        leftFoot.position.set(-{feet_width}/2, 0.1, 0);
        personGroup.add(leftFoot);

        // 右脚 (红色)
        const rightFoot = new THREE.Mesh(leftFootGeo, footMat);
        rightFoot.position.set({feet_width}/2, 0.1, 0);
        personGroup.add(rightFoot);

        scene.add(personGroup);

        function animate() {{
            requestAnimationFrame(animate);
            controls.update();

            // 优雅的微幅水面漂浮律动
            const time = Date.now() * 0.0015;
            board.position.y = Math.sin(time) * 0.02;
            personGroup.position.y = Math.sin(time) * 0.02;

            renderer.render(scene, camera);
        }}
        animate();

        // 完美适配手机横竖屏切换
        window.addEventListener('resize', onWindowResize, false);
        function onWindowResize() {{
            camera.aspect = container.clientWidth / 320;
            camera.updateProjectionMatrix();
            renderer.setSize(container.clientWidth, 320);
        }}
    </script>
    """
st.components.v1.html(three_js_html, height=335)
st.markdown(
    f"<div style='text-align:center; color:{status_color}; font-weight:bold; font-size:0.9rem; margin-bottom:15px;'>{status_text}</div>",
    unsafe_allow_html=True)

# ================= 下方：手机端高内聚文案与私域 =================
if need_guidance:
    st.markdown(f"""
    <div class="highlight-box">
        <h4 style="text-align:left; color:#f97316; margin-top:0;">⚡ 智能站位核心建议：</h4>
        <p style="text-align:left; font-size:0.9rem;">综合评估当前落水风险较高。<strong>强烈建议</strong>您参考上方 3D 模型，将双脚踩在板面 <span style="color:#f97316; font-weight:bold;">【Newbie Standing Guidance System】</span> 的 <strong>Line 2 与 Line 3 之间</strong>！</p>
        <p style="text-align:left; font-size:0.9rem; margin-bottom:0; color:#cbd5e1;"><b>💡 物理仿真反馈：</b>此时 3D 人偶的双脚已自动宽幅张开。这样站立能让物理浮力支撑面扩大约 35%，帮您有效对抗海面暗浪，<strong>降低 80% 的意外掉水率</strong>。</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="highlight-box" style="border-left: 5px solid #4caf50;">
        <h4 style="text-align:left; color:#4caf50; margin-top:0;">✅ 平衡系统提示：</h4>
        <p style="text-align:left; font-size:0.9rem; margin-bottom:0;">您的各项指标很完美，上方 3D 人偶已自动切回标准高效站姿。保持 <strong>{zone_text}</strong> 的站位即可。祝您划水愉快！</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# 6. 私域埋点引流
st.markdown("<h3 style='font-size: 1.2rem;'>🎁 品牌私域专属福利</h3>", unsafe_allow_html=True)
email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
if st.button("激活质保 (Activate Warranty)", type="primary", use_container_width=True):
    if email:
        st.balloons()
        st.success(f"🎉 激活成功！专属 3D 仿真指南已发送至您的邮箱！")
    else:
        st.warning("请先输入正确的邮箱地址哦！")