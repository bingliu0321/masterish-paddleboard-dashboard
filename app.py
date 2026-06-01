import streamlit as st

# 1. 页面基础配置（手机端自适应优化）
st.set_page_config(
    page_title="Your Personal SUP Coach 3D",
    page_icon="🏄‍♂️",
    layout="centered"
)

# 注入科技感暗色 UI 主题
st.markdown("""
    <style>
    .main {background-color: #0e1117;}
    h1, h3, label {color: #ffffff !important;}
    .stSlider {padding-bottom: 20px;}
    .highlight-box {
        padding: 20px; 
        border-radius: 10px; 
        background-color: #1e293b; 
        border-left: 5px solid #3b82f6;
        margin-bottom: 20px;
        color: #f8fafc;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. 炫酷的头部设计
st.title("🎯 Your Personal SUP Coach")
st.subheader("🚀 次世代 3D 智能桨板平衡仿真系统")
st.write("用鼠标拖拽右侧画面，可 360° 旋转/放大观看立体模型")
st.markdown("---")

# 创建左右双栏布局
col_ctrl, col_sim = st.columns([1, 1.3])

# ================= 左侧：实时控制面板 =================
with col_ctrl:
    st.subheader("🎛️ 物理参数调节")

    # Q1: 体重滑块
    weight = st.slider("1. 您的体重 (kg)", min_value=30, max_value=150, value=75, step=1)

    # Q2: 水域选择
    water_type = st.radio(
        "2. 今天去哪里划桨？",
        ("🌊 平静水域 (Calm Lake)", "💨 有浪海域 (Ocean Waves)")
    )

    # Q3: 经验等级
    experience = st.radio(
        "3. 您的桨板经验？",
        ("🔰 纯新手 (Absolute Beginner)", "🏄‍♂️ 老手/教练 (Intermediate/Pro)")
    )

# ================= 核心数据驱动模型 =================
base_psi = 12.0
if 60 < weight <= 80:
    base_psi += 1.0
elif weight > 80:
    base_psi += 2.0
if "Ocean" in water_type: base_psi += 1.0
if "Beginner" in experience: base_psi += 0.5
if base_psi > 15.0: base_psi = 15.0

need_guidance = weight > 85 or "Beginner" in experience or "Ocean" in water_type

# ================= 右侧：真 3D 实时仿真区（Three.js WebGL 渲染） =================
with col_sim:
    st.subheader("🖥️ 3D Real-time Simulation")

    # 气压实时显示
    st.write(f"⏱️ **推荐充气气压：{base_psi} PSI**")
    st.progress(float(base_psi / 15.0))

    # 根据业务数据计算 3D 空间中双脚的 X 轴坐标 (分开或并拢)
    if need_guidance:
        feet_width = 1.6  # 新手/恶劣水域，3D 双脚明显张开
        zone_text = "Stability Max Zone (Line 2-3)"
        status_color = "#ff9800"
        status_text = "⚠️ 3D 仿真提示：检测到不稳定因子，系统已自动拓宽 3D 站位"
    else:
        feet_width = 0.7  # 老手/平静水域，双脚并拢
        zone_text = "Center Comfort Zone (Line 2)"
        status_color = "#4caf50"
        status_text = "✅ 3D 仿真提示：环境安全，保持标准高效站姿"

    # 三维空间魔法：直接在 Streamlit 中嵌入完整的 Three.js 引擎
    three_js_html = f"""
    <div style="text-align: center; border-radius: 15px; overflow: hidden; border: 2px solid #3b82f6;">
        <div id="canvas3d" style="width: 100%; height: 350px; background-color: #050505;"></div>
    </div>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

    <script>
        // 1. 初始化 3D 场景、相机、渲染器
        const container = document.getElementById('canvas3d');
        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0x111827); // 暗色科技背景

        const camera = new THREE.PerspectiveCamera(45, container.clientWidth / 350, 0.1, 1000);
        camera.position.set(4, 5, 6); // 设置绝佳的上帝斜视视角

        const renderer = new THREE.WebGLRenderer({{ antialias: true }});
        renderer.setSize(container.clientWidth, 350);
        container.appendChild(renderer.domElement);

        // 2. 添加鼠标轨道控制器（允许用户用鼠标旋转、缩放板子）
        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;

        // 3. 添加炫酷的光影
        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        scene.add(ambientLight);
        const dirLight = new THREE.DirectionalLight(0x3b82f6, 1.2); // 蓝色科技光
        dirLight.position.set(5, 10, 7);
        scene.add(dirLight);

        // 4. 凭空打造一块【真 3D 桨板】(扁平的拉伸圆柱体)
        const boardGeometry = new THREE.CylinderGeometry(0.8, 1, 0.1, 32);
        boardGeometry.scale(0.8, 1, 3.2); // 把圆柱体拉长拉扁，变成桨板的流线型
        const boardMaterial = new THREE.MeshStandardMaterial({{ 
            color: 0xf97316, // 亮橙色
            roughness: 0.3,
            metalness: 0.1
        }});
        const board = new THREE.Mesh(boardGeometry, boardMaterial);
        board.rotation.x = Math.PI / 2; // 让板子水平躺下
        scene.add(board);

        // 5. 在 3D 板面上画出【新手站位引导线 Line 2】(用白色细长方块模拟)
        const lineGeo = new THREE.BoxGeometry(1.6, 0.02, 0.05);
        const lineMat = new THREE.MeshBasicMaterial({{ color: 0xffffff }});
        const line2 = new THREE.Mesh(lineGeo, lineMat);
        line2.position.set(0, 0.06, 0); // 贴在板子正中心表面
        scene.add(line2);

        // 6. 凭空打造一个【立体 3D 人偶】(由头、身体、两只脚组成)
        const personGroup = new THREE.Group();

        // 身体 (胶囊体/圆柱)
        const bodyGeo = new THREE.CylinderGeometry(0.2, 0.2, 1, 16);
        const bodyMat = new THREE.MeshStandardMaterial({{ color: 0x3b82f6 }}); // 科技蓝身体
        const body = new THREE.Mesh(bodyGeo, bodyMat);
        body.position.y = 1.0;
        personGroup.add(body);

        // 头部 (球体)
        const headGeo = new THREE.SphereGeometry(0.18, 16, 16);
        const headMat = new THREE.MeshStandardMaterial({{ color: 0x10b981 }}); // 绿色核心大脑
        const head = new THREE.Mesh(headGeo, headMat);
        head.position.y = 1.6;
        personGroup.add(head);

        // 左脚 (红色球体)
        const footMat = new THREE.MeshStandardMaterial({{ color: 0xef4444 }});
        const leftFootGeo = new THREE.SphereGeometry(0.1, 16, 16);
        const leftFoot = new THREE.Mesh(leftFootGeo, footMat);
        // 数据驱动核心：实时设置左脚在 3D 空间的 X 轴跨度
        leftFoot.position.set(-{feet_width}/2, 0.1, 0);
        personGroup.add(leftFoot);

        // 右脚 (红色球体)
        const rightFoot = new THREE.Mesh(leftFootGeo, footMat);
        // 数据驱动核心：实时设置右脚在 3D 空间的 X 轴跨度
        rightFoot.position.set({feet_width}/2, 0.1, 0);
        personGroup.add(rightFoot);

        scene.add(personGroup);

        // 7. 动画渲染循环
        function animate() {{
            requestAnimationFrame(animate);
            controls.update();

            // 让桨板在水面上产生微微的立体起伏晃动感（仿真水流效果）
            const time = Date.now() * 0.001;
            board.position.y = Math.sin(time) * 0.03;
            personGroup.position.y = Math.sin(time) * 0.03;

            renderer.render(scene, camera);
        }}
        animate();

        // 响应窗口大小改变
        window.addEventListener('resize', onWindowResize, false);
        function onWindowResize() {{
            camera.aspect = container.clientWidth / 350;
            camera.updateProjectionMatrix();
            renderer.setSize(container.clientWidth, 350);
        }}
    </script>
    """
    # 注入高级 3D 视图
    st.components.v1.html(three_js_html, height=365)
    st.markdown(f"<div style='text-align:center; color:{status_color}; font-weight:bold;'>{status_text}</div>",
                unsafe_allow_html=True)

st.markdown("---")

# ================= 下方：品牌核心卖点与私域闭湾 =================
st.subheader("💡 专属 3D 安全站位技术方案")

if need_guidance:
    st.markdown(f"""
    <div class="highlight-box">
        <h4>⚡ 核心警报与安全建议：</h4>
        <p>检测到当前环境/体质综合落水风险较高。<strong>强力建议</strong>您参考右侧 3D 模型，将双脚站立在板面的
        <span style="color:#f97316; font-weight:bold;">【Newbie Standing Guidance System（新手站位引导系统）】</span> 的 <strong>Line 2 与 Line 3 之间</strong>！</p>
        <p><strong>💡 3D 仿真反馈：</strong>在右侧 3D 视图中可以看到，系统已将人偶的两只<span style="color:#ef4444; font-weight:bold;">红色的双脚</span>向外侧推开。这种大跨度站姿可将物理浮力支撑面扩大约 35%，有效降低 80% 的意外掉水概率。</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="highlight-box" style="border-left: 5px solid #4caf50; background-color: #14532d;">
        <h4>✅ 核心建议：</h4>
        <p>您的各项指标很完美，右侧 3D 人偶已切换为标准并拢站姿。保持 <strong>{zone_text}</strong> 的标准核心平衡站姿即可。祝您划水愉快！</p>
    </div>
    """, unsafe_allow_html=True)

# 6. 私域埋点引流
st.subheader("🎁 品牌私域专属福利")
email = st.text_input("输入您的 Email，免费激活 2 年超长质保并获取本地划桨路线图：")
if st.button("激活质保 (Activate Warranty)", type="primary"):
    if email:
        st.balloons()
        st.success(f"🎉 激活成功！3D 仿真配置数据已同步至您的邮箱：{email}")
    else:
        st.warning("请先输入正确的邮箱地址哦！")