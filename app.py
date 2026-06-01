import streamlit as st

# 1. 页面基础配置（强制 centered 模式）
st.set_page_config(
    page_title="Your Personal SUP Coach 3D",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 2. 注入针对手机端全面优化的极致科技感 CSS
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
    .highlight-box {
        padding: 15px; 
        border-radius: 12px; 
        background-color: #1e293b; 
        border-left: 5px solid #3b82f6;
        margin-top: 15px;
        margin-bottom: 15px;
        color: #f8fafc;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 手机端紧凑型标题
st.title("🎯 Your Personal SUP Coach")
st.caption("🚀 次世代 3D 智能桨板平衡仿真系统")
st.write("👋 在右侧/下方 3D 视窗中单指滑动可 360° 旋转观看立体小人")
st.markdown("---")

# ================= 核心数据驱动模型 =================
st.subheader("🎛️ 物理参数输入 (Interactive Control)")

weight = st.slider("1. 您的体重 / Weight (kg)", min_value=30, max_value=150, value=75, step=1)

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

# ================= 3D 实时平衡仿真区（工业级 Three.js 细致建模） =================
st.subheader("🖥️ 3D 实时平衡仿真 (3D View)")

# 气压实时显示仪表
st.metric(label="推荐充气气压 (Recommended Pressure)", value=f"{base_psi} PSI")
st.progress(float(base_psi / 15.0))

# 根据业务数据精确计算 3D 空间双脚在板子上的间距（限制在合理板宽 0.8 范围内）
if need_guidance:
    feet_width = 0.55  # 新手/恶劣环境，双脚成宽幅站姿
    status_color = "#ff9800"
    status_text = "⚠️ 3D 提示：检测到落水风险，系统已自动拓宽 3D 安全站位"
else:
    feet_width = 0.25  # 老手在平静水域，标准窄幅并拢站姿
    status_color = "#4caf50"
    status_text = "✅ 3D 提示：当前环境安全，保持标准高效窄站姿"

# 注入重构后的 3D 渲染引擎
three_js_html = f"""
    <div id="canvas3d" style="width: 100%; height: 350px; background-color: #111827; border-radius: 12px; border: 2px solid #3b82f6;"></div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

    <script>
        const container = document.getElementById('canvas3d');
        const width = container.clientWidth || window.innerWidth || 320;

        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0x111827);

        // 黄金 3D 观察视角配置
        const camera = new THREE.PerspectiveCamera(40, width / 350, 0.1, 1000);
        camera.position.set(4, 3.5, 5); // 绝佳的 45° 斜俯视视角

        const renderer = new THREE.WebGLRenderer({{ antialias: true }});
        renderer.setSize(width, 350);
        container.appendChild(renderer.domElement);

        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;

        // 环境光与舞台聚光灯
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.7);
        scene.add(ambientLight);
        const dirLight = new THREE.DirectionalLight(0xffffff, 1.0);
        dirLight.position.set(5, 8, 5);
        scene.add(dirLight);

        // 1. 【高仿真流线型 3D 桨板】
        // 重新用胶囊体几何件，横向平躺，完美还原一块拉长的水上运动桨板
        const boardGeo = new THREE.CapsuleGeometry(0.42, 3.0, 16, 32);
        const boardMat = new THREE.MeshStandardMaterial({{ 
            color: 0xf97316, // 品牌标志性亮橙色
            roughness: 0.4,
            metalness: 0.1
        }});
        const board = new THREE.Mesh(boardGeo, boardMat);
        board.rotation.x = Math.PI / 2; // 让板子贴在水面上水平平躺
        scene.add(board);

        // 2. 板面核心安全防滑垫刻度线（Line 2）
        const lineGeo = new THREE.BoxGeometry(0.8, 0.01, 0.04);
        const lineMat = new THREE.MeshBasicMaterial({{ color: 0xffffff }});
        const line2 = new THREE.Mesh(lineGeo, lineMat);
        line2.position.set(0, 0.42, 0); // 精准置于板子表面
        scene.add(line2);

        // 3. 【人体工程学 3D 人偶骨骼组】
        const person = new THREE.Group();

        // 骨盆/臀部
        const pelvisGeo = new THREE.BoxGeometry(0.3, 0.1, 0.15);
        const skinMat = new THREE.MeshStandardMaterial({{ color: 0x3b82f6, roughness: 0.5 }}); // 科技蓝防晒服
        const pelvis = new THREE.Mesh(pelvisGeo, skinMat);
        pelvis.position.y = 1.2;
        person.add(pelvis);

        // 躯干/胸部
        const torsoGeo = new THREE.CylinderGeometry(0.18, 0.15, 0.4, 16);
        const torso = new THREE.Mesh(torsoGeo, skinMat);
        torso.position.y = 1.45;
        person.add(torso);

        // 头部 (智慧绿核心)
        const headGeo = new THREE.SphereGeometry(0.1, 16, 16);
        const headMat = new THREE.MeshStandardMaterial({{ color: 0x10b981 }});
        const head = new THREE.Mesh(headGeo, headMat);
        head.position.y = 1.75;
        person.add(head);

        // 展开的双臂（平衡姿态）
        const armGeo = new THREE.CylinderGeometry(0.04, 0.04, 0.35, 8);
        // 左臂
        const leftArm = new THREE.Mesh(armGeo, skinMat);
        leftArm.position.set(-0.25, 1.5, 0);
        leftArm.rotation.z = Math.PI / 3; // 微微张开
        person.add(leftArm);
        // 右臂
        const rightArm = new THREE.Mesh(armGeo, skinMat);
        rightArm.position.set(0.25, 1.5, 0);
        rightArm.rotation.z = -Math.PI / 3;
        person.add(rightArm);

        // 下肢双腿与红鞋（数据驱动核心结构）
        const legGeo = new THREE.CylinderGeometry(0.05, 0.04, 0.7, 12);
        const footMat = new THREE.MeshStandardMaterial({{ color: 0xef4444 }}); // 标志性红色防护鞋
        const footGeo = new THREE.BoxGeometry(0.08, 0.06, 0.16);

        // 计算当前数据驱动的左右腿斜率和位置
        const leftX = -{feet_width} / 2;
        const rightX = {feet_width} / 2;

        // 左腿与左脚
        const leftLeg = new THREE.Mesh(legGeo, skinMat);
        leftLeg.position.set((leftX + 0) / 2, 0.85, 0);
        leftLeg.rotation.z = Math.atan2(leftX, 0.7); // 动态根据站宽产生大腿内收肌斜率
        person.add(leftLeg);

        const leftFoot = new THREE.Mesh(footGeo, footMat);
        leftFoot.position.set(leftX, 0.46, 0.04);
        person.add(leftFoot);

        // 右腿与右脚
        const rightLeg = new THREE.Mesh(legGeo, skinMat);
        rightLeg.position.set((rightX + 0) / 2, 0.85, 0);
        rightLeg.rotation.z = Math.atan2(rightX, 0.7);
        person.add(rightLeg);

        const rightFoot = new THREE.Mesh(footGeo, footMat);
        rightFoot.position.set(rightX, 0.46, 0.04);
        person.add(rightFoot);

        scene.add(person);

        // 让模型群组在 3D 空间水平立起来，正面迎向摄像机
        person.position.set(0, 0, 0);
        board.position.set(0, 0, 0);

        // 4. 实时动态水面仿真动画
        function animate() {{
            requestAnimationFrame(animate);
            controls.update();

            // 微微的立体晃动感
            const time = Date.now() * 0.0015;
            const wave = Math.sin(time) * 0.02;
            board.position.y = wave;
            person.position.y = wave;
            // 身体产生微幅的物理核心平衡晃动
            torso.rotation.z = Math.sin(time * 2) * 0.01;
            head.rotation.z = Math.sin(time * 2) * 0.01;

            renderer.render(scene, camera);
        }}
        animate();
    </script>
"""

# 渲染 3D
st.components.v1.html(three_js_html, height=365)
st.markdown(
    f"<div style='text-align:center; color:{status_color}; font-weight:bold; font-size:0.95rem; margin-bottom:15px;'>{status_text}</div>",
    unsafe_allow_html=True)

st.markdown("---")

# ================= 下方：核心建议与私域 =================
st.subheader("💡 专属安全站位技术方案")

if need_guidance:
    st.markdown(f"""
    <div class="highlight-box">
        <h4 style="text-align:left; color:#f97316; margin-top:0;">⚡ 智能站位核心建议：</h4>
        <p style="text-align:left; font-size:0.9rem;">综合评估当前落水风险较高。<strong>强烈建议</strong>您参考上方 3D 仿真，将双脚踩在板面 <span style="color:#f97316; font-weight:bold;">【Newbie Standing Guidance System】</span> 的 <strong>Line 2 与 Line 3 之间</strong>！</p>
        <p style="text-align:left; font-size:0.9rem; margin-bottom:0; color:#cbd5e1;"><b>💡 3D 物理反馈：</b>上方 3D 人偶已动态将<span style="color:#ef4444; font-weight:bold;">红色的双脚</span>向外侧推开、张开双臂。这样站立可将物理浮力支撑面扩大约 35%，有效抵抗水面暗浪，<strong>降低 80% 的意外掉水率</strong>。</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="highlight-box" style="border-left: 5px solid #4caf50;">
        <h4 style="text-align:left; color:#4caf50; margin-top:0;">✅ 平衡系统提示：</h4>
        <p style="text-align:left; font-size:0.9rem; margin-bottom:0;">您的各项指标很完美，上方 3D 人偶已自动切回标准窄幅并拢站姿。保持中心线（Line 2）高效站位即可。祝您划水愉快！</p>
    </div>
    """, unsafe_allow_html=True)

# 私域引流
st.subheader("🎁 品牌私域专属福利")
email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
if st.button("激活质保 (Activate Warranty)", type="primary", use_container_width=True):
    if email:
        st.balloons()
        st.success(f"🎉 激活成功！专属 3D 仿真指南已发送至您的邮箱！")
    else:
        st.warning("请先输入正确的邮箱地址哦！")