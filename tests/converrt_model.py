import mujoco
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
urdf_path = os.path.join(current_dir, "../rokae_control/assests/xmate_pro7.urdf")
urdf_path = os.path.abspath(urdf_path)

# 1. 读入你的 URDF
model = mujoco.MjModel.from_xml_path(urdf_path)

# 2. 核心魔法：将其保存为纯血的 MuJoCo 原生 XML
native_xml_path = os.path.join(current_dir, "../rokae_control/assests/xmate_pro7_native.xml")
mujoco.mj_saveLastXML(native_xml_path, model)

print(f"✅ 成功生成纯血机械臂模型：{native_xml_path}")