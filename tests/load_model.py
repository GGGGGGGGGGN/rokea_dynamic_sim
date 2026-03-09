import mujoco
from rokae_control.assests import get_model_path_xml,get_scene_path_xml

xml_path = get_model_path_xml()
scene_path = get_scene_path_xml()
# 加载模型
model = mujoco.MjModel.from_xml_path(scene_path)

# 创建数据对象（用于存储状态）
data = mujoco.MjData(model)

print("=" * 50)
print("MuJoCo 模型基本信息")
print("=" * 50)

# 1. 基本维度信息
print(f"\n【自由度】")
print(f"  nq (位置坐标数):     {model.nq}")      # 广义位置坐标数量
print(f"  nv (速度坐标数):     {model.nv}")      # 广义速度坐标数量  
print(f"  nu (控制输入数):     {model.nu}")      # 执行器数量
print(f"  nbody (刚体数):      {model.nbody}")    # 刚体数量（含世界）
print(f"  njnt (关节数):       {model.njnt}")     # 关节数量
print(f"  ngeom (几何体数):    {model.ngeom}")    # 几何体数量
print(f"  nmesh (网格数):      {model.nmesh}")    # 网格数量
print(f"  nu (执行器数):     {model.nu}")     # 执行器数量

# 2. 时间步长
print(f"\n【仿真参数】")
print(f"  timestep (时间步长): {model.opt.timestep} s")
print(f"  重力加速度:          {model.opt.gravity}")

# 3. 关节信息
print(f"\n【关节列表】")
for i in range(model.njnt):
    joint_id = i
    joint_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, joint_id)
    joint_type = model.jnt_type[i]  # 0: free, 1: ball, 2: slide, 3: hinge
    type_names = {0: "free", 1: "ball", 2: "slide", 3: "hinge"}
    qpos_idx = model.jnt_qposadr[i]
    qvel_idx = model.jnt_dofadr[i]
    range_min = model.jnt_range[i][0]
    range_max = model.jnt_range[i][1]
    
    print(f"  [{i}] {joint_name}: type={type_names.get(joint_type, 'unknown')}, "
          f"qpos_idx={qpos_idx}, range=[{range_min:.3f}, {range_max:.3f}]")

# 4. 刚体信息
print(f"\n【刚体列表】")
for i in range(model.nbody):
    body_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, i)
    parent_id = model.body_parentid[i]
    parent_name = "world" if parent_id == 0 else mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, parent_id)
    print(f"  [{i}] {body_name} (parent: {parent_name})")

# 5. 执行器信息
print(f"\n【执行器列表】")
for i in range(model.nu):
    act_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
    trntype = model.actuator_trntype[i]  # 传动类型
    ctrl_range = model.actuator_ctrlrange[i]
    print(f"  [{i}] {act_name}: ctrl_range=[{ctrl_range[0]:.1f}, {ctrl_range[1]:.1f}]")

# 6. 初始状态
print(f"\n【初始状态】")
print(f"  qpos (初始位置): {data.qpos[:min(10, model.nq)]}")  # 只显示前10个
print(f"  qvel (初始速度): {data.qvel[:min(10, model.nv)]}")

# # 7. 查看所有可用属性
# print(f"\n【模型对象所有属性】")
# print(f"  {dir(model)}")