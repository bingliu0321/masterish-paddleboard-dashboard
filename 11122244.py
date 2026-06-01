import qrcode
from qrcode.constants import ERROR_CORRECT_H  # 使用高级别纠错，适合户外丝印

# 你的专属公网链接
url = "https://paddleboard-dashboard--analysis.streamlit.app"

# 1. 配置二维码对象
qr = qrcode.QRCode(
    version=1,                    # 控制二维码的大小，1是最小
    error_correction=ERROR_CORRECT_H, # 使用最高级别纠错 (H)，即使图片损毁 30% 也能扫出
    box_size=10,                   # 每个小方格的像素大小
    border=4,                      # 边框空白格数 (标准为4)
)

# 2. 添加数据
qr.add_data(url)
qr.make(fit=True)

# 3. 生成图片（纯黑色像素，白色背景）
img = qr.make_image(fill_color="black", back_color="white")

# 4. 保存为本地图片
filename = "paddle_dashboard_final_qr.png"
img.save(filename)

print(f"✅ 生成成功！最高清晰度二维码已保存至当前项目目录下：{filename}")
print(f"👉 您可以立刻扫码测试，并通过右键另存为或截图保存，发给工厂和美工使用。")