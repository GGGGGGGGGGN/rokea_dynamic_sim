import mujoco
import mujoco.viewer
import time
from rokae_control.assests import get_scene_path_xml

# 1. 获取场景XML路径
scene_path = get_scene_path_xml()

# 2. 加载模型与数据
model = mujoco.MjModel.from_xml_path(scene_path)
data = mujoco.MjData(model)

print("正在启动 MuJoCo 可视化器...")
print("提示：关闭窗口即可退出程序")

# 3. 启动交互式可视化器 (这会导致程序阻塞，直到你关闭窗口)
mujoco.viewer.launch(model, data)

# 如果你希望在可视化器运行的同时，后台继续执行控制逻辑代码，可以使用 launch_passive：
"""
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        step_start = time.time()

        # --- 这里可以插入你的控制逻辑 / 逆运动学求解等操作 ---
        
        # 步进物理引擎
        mujoco.mj_step(model, data)

        # 同步更新视图
        viewer.sync()

        # 控制仿真速度与真实时间一致
        time_until_next_step = model.opt.timestep - (time.time() - step_start)
        if time_until_next_step > 0:
            time.sleep(time_until_next_step)
"""
