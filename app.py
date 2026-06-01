import streamlit as st

# 1. 页面基础配置（强制 centered 模式）
st.set_page_config(
    page_title="Your Personal SUP Coach 3D",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 2. 原生高颜值标题（不再使用危险的 HTML 标签）
st.title("🎯 Your Personal SUP Coach")
st.caption("🚀 次世代 3D 智能桨板平衡仿真系统")
st.write("👋 在手机屏幕上单指滑动可旋转、双指捏合可放大模型")
st.markdown("---")

# ================= 核心数据驱动模型 =================
st.subheader("🎛️ 物理参数输入 (Interactive Control)")

# Q1: 体重滑块
weight = st.slider("1. 您的体重 / Weight (kg)", min_value=30, max_value=150, value=75, step=1)

# Q2: 水域选择
water_type = st.radio(
    "2. 今天去哪里划桨？ / Environment",
    ("🌊 平静水域 (Calm Lake)", "💨 有浪海域 (Ocean Waves)")
)

# Q3: 经验等级
experience = st.radio(
    "3. 您的桨板经验？ / Experience",
    ("🔰 纯新手 (Beginner)", "🏄‍♂️ 老手/教练 (Pro)")
)

# 核心算法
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

# ================= 3D 实时平衡仿真区 =================
st.subheader("🖥️ 3D 实时平衡仿真 (3D View)")

# 原生推荐气压显示
st.metric(label="推荐充气气压 (Recommended Pressure)", value=f"{base_psi} PSI")
st.progress(float(base_psi / 15.0))

# 根据业务数据计算双脚的间距
if need_guidance:
    feet_width = 1.6  # 3D 机器人双脚明显张开
    status_text = "⚠️ 3D 提示：检测到不稳定环境，已拓宽 3D 安全站位"
else:
    feet_width = 0.7  # 双脚并拢
    status_text = "✅ 3D 提示：当前状态安全，保持标准并拢站姿"

# 重新精简的 Three.js 脚本，直接写死自适应容器，彻底解决手机端不加载问题
three_js_html = f"""
    <div id="canvas3d" style="width: 100%; height: 320px; background-color: #111827; border-radius: 12px;"></div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

    <script>
        // 强制获取容器的真实宽度
        const container = document.getElementById('canvas3d');
        const width = container.clientWidth || window.innerWidth || 300;

        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0x111827);

        const camera = new THREE.PerspectiveCamera(45, width / 320, 0.1, 1000);
        camera.position.set(3.5, 4.5, 5.5);

        const renderer = new THREE.WebGLRenderer({{ antialias: true }});
        renderer.setSize(width, 320);
        container.appendChild(renderer.domElement);

        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;

        // 光照
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.8);
        scene.add(ambientLight);
        const dirLight = new THREE.DirectionalLight(0x3b82f6, 1.2);
        dirLight.position.set(5, 10, 7);
        scene.add(dirLight);

        // 3D 桨板
        const boardGeometry = new THREE.CylinderGeometry(0.8, 1, 0.1, 32);
        boardGeometry.scale(0.8, 1, 3.2);
        const boardMaterial = new THREE.MeshStandardMaterial({{ color: 0xf97316 }});
        const board = new THREE.Mesh(boardGeometry, boardMaterial);
        board.rotation.x = Math.PI / 2;
        scene.add(board);

        // 人偶组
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

        // 渲染循环
        function animate() {{
            requestAnimationFrame(animate);
            controls.update();
            const time = Date.now() * 0.0015;
            board.position.y = Math.sin(time) * 0.02;
            personGroup.position.y = Math.sin(time) * 0.02;
            renderer.render(scene, camera);
        }}
        animate();
    </script>
"""

# 用 Streamlit 标准组件渲染 HTML/JS
st.components.v1.html(three_js_html, height=330)
st.info(status_text)

st.markdown("---")

# ================= 下方：核心建议与私域闭环 =================
st.subheader("💡 专属安全站位技术方案")

if need_guidance:
    st.warning(
        "⚡ **智能站位核心建议：** 综合评估当前落水风险较高。强力建议您参考上方 3D 模型，将双脚站在板面【Newbie Standing Guidance System】的 Line 2 与 Line 3 之间！双脚张开可将物理浮力支撑面扩大约 35%，降低 80% 的意外掉水率。")
else:
    st.success("✅ **平衡系统提示：** 您的各项指标很完美，上方 3D 人偶已自动切回标准高效站姿。保持中心线（Line 2）站位即可。")

st.markdown("---")

# 6. 私域埋点引流
st.subheader("🎁 品牌私域专属福利")
email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
if st.button("激活质保 (Activate Warranty)", type="primary", use_container_width=True):
    if email:
        st.balloons()
        st.success(f"🎉 激活成功！专属指南已发送至：{email}")
    else:
        st.warning("请先输入正确的邮箱地址哦！")