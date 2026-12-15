---
document_id: "RSI-025"
title_zh: "RISE 与 MicroDuck 自主跌倒恢复及机器人递归自我改进研究"
title_en: "RISE for MicroDuck: Perceptive Fall Recovery, Autonomous Experimentation and Robot Recursive Self-Improvement"
language: "zh-CN"
kind: "research_report"
evidence_as_of: "2026-12-15"
indexed_on: "2026-12-15"
---

# RISE 与 MicroDuck 自主跌倒恢复及机器人递归自我改进研究

<!-- BEGIN GENERATED READING SUMMARY -->
## 阅读摘要 · Reading Summary

**核心问题：** MicroDuck 靠墙跌倒后，怎样选择起身方向并继续任务？如何验证恢复经验能否降低下一轮学习的成本？

- [AUTHOR_REPORT] [AS_OF:2026-12-15] RISE 作者在无引导仿真中报告 93.0% 的恢复成功率和 1.4 kN 的峰值接触力。G1 真机演示另行展示了靠墙恢复与方向引导。
- [LOCAL_RESULT] [AS_OF:2026-12-15] 在理想平板算例中，正前方 8 cm 的 64 条测距中心射线均因过近被过滤，正侧方 15 cm 的 64 条射线均未碰到板。两种情况都不能据此判断空间可通行。
- [PROPOSAL] 以 VelStand 完整恢复流程为基线，比较动作选择、环境真值与可部署感知对安全起身和续行的影响，再用等预算试验检验失败采样对后续技能的价值。

**适用边界：** 核对作者项目页、视频、摘要转载和 MicroDuck 源码。未核读论文全文。本地只复算了射线几何，未实施 MicroDuck 恢复训练、动力学仿真对照或真机部署。

**相关文档：** [RSI-006 HG-DAgger 中文调研与人工接管证据链方案](../hg-dagger-research/hg-dagger-research.zh-CN.md)；[RSI-010 MicroDuck 在电子维修店交错通道中的训练与双引擎盲测](../ropedia-xperience-2/MicroDuck%E5%95%86%E9%93%BA%E4%BA%A4%E9%94%99%E9%80%9A%E9%81%93%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%8F%8C%E5%BC%95%E6%93%8E%E7%9B%B2%E6%B5%8B%E6%80%BB%E7%BB%93_20261119_093806.md)；[RSI-018 如何让一次实验的结果能成为下一次实验的输入](../%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5/%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5.zh-CN.md)；[RSI-019 LingBot-Touch 与 Robot RSI：触觉表征和真实接触反馈中文调研](../lingbot-touch-research/lingbot-touch-research.zh-CN.md)；[RSI-020 MicroDuck 六次仿真训练：从单脚承重到双螺帽归拢投篮](../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md)；[RSI-022 MicroDuck 嘴持球拍稳球仿真实验](../duck-play-pingpang-rearch/README.md)；[RSI-023 NDM Gym 与 MicroDuck RSI 中文技术调研](../ndm-gym-research/ndm-gym-research.zh-CN.md)；[RSI-024 Holosoma-Tracker 与 Robot RSI 中文技术调研](../holosoma-tracker-research/holosoma-tracker-research.zh-CN.md)

[返回总目录 · Research Index](../README.md)
<!-- END GENERATED READING SUMMARY -->

调研日期为 2026-12-15（新加坡时间）。

**建议先在 MicroDuck 上做一次靠墙起身实验。** 把倒地姿态固定下来，分别把柜子放在左边和右边。观察机器人能否改变起身方向，让头、喙和腿避开柜子，站稳后继续走到下一个路标。这个试验能把“会起身”和“会根据环境选择起身方式”分开测量。

对 Robot RSI，最重要的后续问题是机器人的失败记录能否改善下一轮训练。在相同的人工干预时间与计算预算下，利用这些记录的流程能否让机器人更快学会下一项任务？

## 1. 从演示中的两条路线看 RISE

| 项目 | 资料 |
|---|---|
| 论文 | [Test-Time Motion Steering for Perceptive Humanoid Fall Recovery][paper]，arXiv 2610.30061 |
| 中文译名 | 面向感知式人形机器人跌倒恢复的推理时运动引导 |
| 作者与机构 | Osher Azulay、Cheng-Lin Hsieh、Stella X. Yu，密歇根大学安娜堡分校。前两位作者贡献相同 |
| 方法与平台 | RISE（Perceptive Recovery via Intent Steering），真机演示使用宇树 Unitree G1 |
| 演示 | [官方项目页][site] · [完整视频，1 分 59 秒][video] · [靠墙对照][wall] · [两条路径，约 1:12][path] |
| 公开材料 | [作者仓库][repo]含网页和演示媒体。核查版本的代码入口显示 “Coming soon”，其中没有可直接运行的训练实现 |

[![同一个仰躺姿态对应两组不同的目标路径点，点击播放路径演示][poster]][path]

*图 1　作者的[路径引导演示封面][poster]。点击图片可看[视频中的两条路线][path]。图像及视频来自 Osher Azulay、Cheng-Lin Hsieh 和 Stella X. Yu 的 RISE 项目。*

视频约 1 分 12 秒处，画面上方的 Route 1 和 Route 2 对应两条恢复路线。下方的 **Pelvis path** 表示骨盆在水平面上的运动。黄色点是指定位置（Command），粉色线是实际轨迹（Actual）。这段画面来自仿真，图中没有标出可直接用于 MicroDuck 的厘米尺度。

在[靠墙真机演示][wall]里，机器人可以成功站起，腿却在起身途中撞到挡板。加入深度观测后，机器人能调整动作。再加入方向引导，机器人从恢复开始就倾向于向开阔侧移动。这三个片段说明了选择恢复路线的实际意义，不能据此估计整批试验的碰撞概率。

| 可引导的目标 | 机器人要解决的问题 | 在 MicroDuck 上可测的量 |
|---|---|---|
| 路径 Path | 起身时身体从哪里经过？ | 躯干、头、喙和脚与柜壁的最小间距 |
| 朝向 Heading | 站稳时面向哪里？ | 站稳时与下一路标方向的夹角 |
| 速度 Speed | 希望什么时候站起来？ | 恢复时间、二次跌倒率和冲击峰值 |

## 2. 如何在推理时改变起身动作

[![RISE 四阶段架构，从动作库、教师蒸馏到视觉扩散规划和推理时引导][methodimg]][methodimg]

*图 2　[RISE 官方方法图，可打开原图][methodimg]。来源为密歇根大学 RISE 项目组，见[方法说明][method]。*

[FACT] 作者把需要引导的目标放在预测的身体状态上。以“往右边起身”为例，人能直接描述希望躯干经过哪里，而每个电机该怎样转动还取决于当前姿态、地面支撑和接触情况。两者由下面四个阶段连接。

1. **建立恢复动作库（Recovery Repertoire）。** 在录制动作中寻找彼此兼容的帧，拼接成不同长度的起身参考，再与地形粗略对齐。教师策略通过强化学习在仿真中执行这些参考。同一仰躺姿态可以有向左、向右或原地起身等不同解法。
2. **学习可复用的动作表示（Recovery Vocabulary）。** 从教师实际完成的动作中提取紧凑的运动编码。通过 DAgger 蒸馏，反馈解码器学习把运动编码、关节与姿态等本体观测、第一视角深度图转换为电机动作。
3. **先预测未来身体状态（Visual State-First Diffusion）。** 视觉扩散规划器使用解码器实际执行产生的数据，学习未来身体状态和运动编码之间的关系。这样，规划器能依据执行时可能出现的轨迹来选择动作。
4. **在推理时引导（Test-Time Steering）。** 通过路径、朝向或起身速度的任务代价引导预测状态，再根据引导后的状态生成运动编码。执行一小段后，用新观测重新规划。对于已学会的动作范围，改变目标不需要逐项重训网络。

```mermaid
flowchart TD
    A["读取本体状态和环境深度"] --> B["预测未来身体状态"]
    C["给定路径、朝向或起身时机"] --> D["用任务代价引导预测状态"]
    B --> D
    D --> E["生成运动编码"]
    E --> F["反馈控制器执行一小段动作"]
    F --> G{"是否已经站稳？"}
    G -->|尚未站稳| A
    G -->|已经站稳| H["检查定位与任务状态"]
```

图中最后的任务状态检查是 MicroDuck 应用建议。RISE 展示的是恢复运动的生成与执行。恢复导航、复查嘴部物体和恢复实验还需要上层程序处理。

## 3. 作者报告了哪些结果

### 3.1 RISE 的无引导仿真

[AUTHOR_REPORT] 作者[视频约 1:52 的对照图][results]标注为 “Unguided recovery in simulation”。按图中数值整理如下。

| 方法 | 恢复成功率 | 峰值接触力 |
|---|---:|---:|
| FIRM | 8.2% | 6.5 kN |
| VIGOR | 80.8% | 2.5 kN |
| **RISE** | **93.0%** | **1.4 kN** |

按展示值计算，RISE 比 VIGOR 高 **12.2 个百分点**，峰值接触力低 **44%**。这张图对比无引导恢复，无法单独衡量路径引导的增益，也没有给出 G1 真机或 MicroDuck 的成功率。机器人的质量和接触部位不同，不能将这里的千牛数值直接用作 MicroDuck 的保护阈值。

本次核对了[官方网页源码][sitecode]、方法图、视频和[公开转载的论文摘要][abstract]。调研时无法读取 arXiv 全文。视频图表未列试验分母、完整地形分布或统计区间，故不据此判断统计显著性。文末保留[论文原始入口][paper]供后续核查。

### 3.2 MicroDuck 已有 VelStand，为什么还值得做

[FACT] Pollen Robotics 的 [VelStand][velstand] 把行走、站立、保护性摔倒和起身放在同一策略中。默认的 [robotd 恢复流程][robotd] 会在判断即将跌倒时减小控制增益，等待身体运动减弱，逐渐恢复目标姿态，再把控制权交还给零速度命令下的 VelStand。若起身卡住，系统可以重试，重试耗尽后停驻并等候扶正。

| 能力 | MicroDuck 已有基础 | 值得验证的扩展 |
|---|---|---|
| 起身与保护 | 跌倒检测、保护动作、起身和重试 | 依据障碍位置选择支撑顺序和翻身方向 |
| 环境感知 | 可选头部测距，已有行走避障逻辑 | 检查倒地后传感器能看到的区域及动作扫过的空间 |
| 路径、朝向和速度 | 现有策略接收速度、头部及身体姿态等命令 | 增加恢复路径、结束朝向和起身时机的独立目标 |
| 失败处理 | 重试或等待人工扶正 | 记录失败原因，选择不同恢复方式，判断能否续做任务 |

[AUTHOR_REPORT] Pollen 的[起身评测记录][battery]采用含齿轮间隙的仿真，每种初态族使用 2 × 128 个环境，测试窗口 12 秒。下表与上一节的 RISE 数据来自不同平台和评测方法，两表的百分比不能直接排名。

| MicroDuck 仿真项目 | VelStand v7 | VelStand v8 |
|---|---:|---:|
| 随机关节姿态仰躺起身成功率 | 73% | 94% |
| 随机关节姿态仰躺卡住率 | 26.6% | 5.9% |
| 随机关节姿态侧躺起身成功率 | 91% | 96% |
| 坐姿起身成功率 | 89% | 99% |

**真机上发生了回滚。** Pollen 报告 v8 在机器人上的整体表现比 v7 差，随后将 v7 原权重重新发布为 v9。记录没有说明真机仰躺起身这个单项下降了多少。这个案例支持保留独立真机验收、旧技能回归和可回退的版本。[官方版本说明][rollback]

## 4. MicroDuck 的三项适配难题

### 4.1 手臂缺失，头部既可能支撑也可能受撞击

MicroDuck 无法复制 G1 的手臂撑地动作。[训练配置][contact]专门区分用头部缓慢支撑和头部撞地。若把所有头部接触都记为失败，可能连正常的起身动作也一起排除。评测应分别记录地面支撑、头壳或喙撞柜、舵机外壳冲击与持续堵转。

[PROPOSAL] 先在 MicroDuck 自身模型上生成仰躺向左翻、向右翻、侧躺和俯卧恢复，再加入狭窄空间。嘴部持物时另设试验，先判断物体是否仍被夹稳、释放后会不会挡住起身路径。此处没有假设具体夹持力、开口或载荷。

[策略接口][layout]也有版本差异。旧模型采用 61 维观测和 14 维动作。加入嘴部关节的版本采用 65 维观测和 15 维动作。两套输入都没有深度图或起身路径字段。对照实验应锁定机器人模型、关节顺序、策略文件和嘴部状态。

### 4.2 离障碍很近时，测距可能不再提供有效障碍点

[FACT] 头部可选 ToF（飞行时间）传感器提供 8 × 8 个测距区，水平和垂直视场各 45°，默认频率为 15 Hz。独立的测距进程发布数据，现有 50 Hz 电机控制循环没有直接读取深度。[测距进程][tofd] · [频率设置][rate] · [视场与分区][fov]

[LOCAL_RESULT] 用[独立计算脚本](tof_panel_check.py)复算一个理想场景。传感器光心离地 8 cm、水平朝前。宽 30 cm、高 30 cm 的竖直平板下缘着地，板面朝向光心。距离从光心到板面按水平方向量取。每区取一条中心射线，先求射线与有限板面的交点，再应用官方的[地面与近距离过滤规则][filter]。

| 板面位置 | 保留为障碍点 | 过近被过滤 | 判为地面 | 未与板相交 |
|---|---:|---:|---:|---:|
| 正前方 15 cm | 64 | 0 | 0 | 0 |
| 正前方 9.5 cm | 16 | 48 | 0 | 0 |
| 正前方 8 cm | 0 | 64 | 0 | 0 |
| 正侧方 15 cm | 0 | 0 | 0 | 64 |

为什么 9.5 cm 处还有 16 条射线？对于正对传感器的板，水平射程等于垂直板面的距离除以方位角的余弦。最外两列的中心方位角为 ±19.6875°，水平射程约 10.09 cm，刚好越过 10 cm 软件门槛。正前方 8 cm 时，即使最外列也只有约 8.50 cm。

在仓库根目录运行以下命令即可复算四行数据并检查左右镜像，仅需 Python 3 标准库。

```bash
python3 rise-research/tof_panel_check.py
```

**相同的零命中数可能有不同原因。** 前方过近时射线打到了板，软件把读数归为 `TooClose`。侧方的有限板则完全在中心射线覆盖范围之外。这里的 10 cm 是软件过滤条件。算例忽略传感器噪声、测距状态、其他遮挡和历史观测，也没有模拟跌倒动力学，不能据此推算真机检出率。

[PROPOSAL] 将过近、视野外和失效观测分别保存。结合跌倒前的局部障碍记录、惯性测量单元（IMU）、头颈关节角和可用的接触信号判断方向。电子皮肤可以作为后续触觉实验候选。空间是否足够仍不确定时，保留安全停止和人工接管。

### 4.3 跌倒会中断定位

[FACT] [MicroDuck 地图设计][mapping]将跌倒列为破坏里程计连续性的事件。系统仅保留大致位姿用于重新定位。即使跌倒前知道柜子在地图上的位置，跌倒后喙到柜子的实际间距仍有不确定性。

[PROPOSAL] 先在机身坐标系下检查局部空间和身体各部位扫过的范围。站稳后重新定位，确认下一路标和物体位置，再恢复导航。可用仿真真值或独立外部定位帮助诊断，部署组只能使用机器人实际可获得的观测。

## 5. 从一次自主恢复到 Robot RSI

[DISCUSSION] 在嘴部拾取实验里，跌倒可能迫使人扶起机器人、重新摆放物体并重启任务。自主起身能减少其中一部分干预。若物体已经滚走，机器人仍须重新观察目标，必要时重置场景。为了判断改进发生在哪里，需要分开回答三个问题。

| 层次 | 问题 | 有说服力的证据 |
|---|---|---|
| 任务内纠错 | 当场能否换一个方向起身？ | 同一策略面对左右镜像障碍时，能安全站稳并续行 |
| 跨回合学习 | 过去的失败是否改善下一版策略？ | 冻结更新版本后，在未参与选参的布局上提高完成率，并保留旧能力 |
| 改进学习过程 | 对失败的分析能否帮助后续任务学得更快？ | 更换技能后，改进的采样或教师选择流程以更少的训练和人工成本达到同一验收标准 |

RISE 直接展示第一层的运动引导。后两层需要额外的训练、记忆和独立评价。下面是拟议的 MicroDuck 实验流程。

```mermaid
flowchart TD
    A["执行任务"] --> B{"任务是否成功？"}
    B -->|成功| C["保存成功轨迹与成本"]
    B -->|失败| D["保存失败前后的状态和接触记录"]
    D --> E{"是否有可行的恢复动作？"}
    E -->|有| F["检查空间并执行候选动作"]
    E -->|无或观测不足| G["停止并记录人工干预"]
    F --> H{"能否站稳、定位并确认任务状态？"}
    H -->|能| A
    H -->|不能| G
    C --> I["汇总实验记录"]
    D --> I
    G --> I
    I --> J["按失败原因生成训练场景"]
    J --> K["训练候选策略"]
    K --> L{"独立验收和旧能力回归是否通过？"}
    L -->|通过| M["接受新版本，保留回滚点"]
    L -->|未通过| N["保留基线，记录原因"]
    M --> A
    N --> A
```

每次跌倒至少保存起始任务、父策略版本、场景与种子、跌倒前后的姿态和命令、测距有效性、预测与实际轨迹、接触部位、恢复候选、重试次数、人工复位耗时以及原任务结果。由这些记录决定下一步该检查哪个环节。

| 观察到的失败 | 下一轮优先检查 |
|---|---|
| 跌倒后能站起，但头壳碰柜 | 对照预测和实际的头喙轨迹，检查可用空间与动作选择 |
| 仿真真值组能避开，传感器组不能 | 复查近距离过滤、视野、时间对齐和定位置信度 |
| 已站稳却走向错误路标 | 复查重定位和任务进度恢复 |
| 起身后嘴部物体已掉落 | 重新识别物体，单独评价能否重拾并继续任务 |
| 仿真提高，实机表现退步 | 保留已接受版本，核查传动间隙、执行延迟和接触模型 |

## 6. 建议实验与评价

### 6.1 在商铺交错通道做配对试验

[PROPOSAL] [RSI-010 的商铺实验][r10]记录过一次 PhysX 开发失败，机器人过第三个路标后头壳碰到右墙。在这个位置布置左右镜像障碍，建立独立的倒地恢复任务。原报告使用 14 关节的 `alpha_walking.onnx`，在简化地图上直接读取仿真位姿，非足部触地已算失败。保留原来的无跌倒行走验收及其 160/160 双引擎结果，单独报告新任务。原成绩不能当作 VelStand 靠墙起身的基线。

先沿用 [VelStand 仿真评测][bench]中的起身、行走和推扰测试思路，再添加障碍接触、重新定位和续行。四组共用相同倒地初态、关节配置和扰动。B、C、D 使用相同的 MicroDuck 候选动作库，C 与 D 共用同一选择算法，仅改变可见的环境信息。

| 组别 | 控制与观测条件 | 要回答的问题 |
|---|---|---|
| A | 原始 VelStand 和现有跌倒保护、等待、重试、停驻流程 | 现有完整系统能做到什么？ |
| B | 多种起身候选，按倒地姿态使用固定选择规则 | 增加动作候选本身有没有用？ |
| C | 用仿真真值提供局部障碍位置，按空间和目标选动作 | 若能准确看到障碍，改变方向还有多少收益？ |
| D | 用实机可获得的测距、姿态和历史观测选动作，允许放弃 | 有限观测下还能保留多少收益？ |

首轮每组使用 4 种倒地姿态（仰、俯、左侧、右侧）× 4 种环境（开阔、左墙、右墙、窄通道）× 3 档地面摩擦 × 20 个种子，共 **960 个配对初态**。四组每个引擎合计 **3,840 回合**。若 MuJoCo 与 PhysX 都完整执行，预算为 7,680 回合。新布局盲测、旧能力回归和真机复测另计。这些是计划预算。

建议在开发集上先确定摩擦值、墙距、稳定站立判据、接触上限和各时间窗，登记后冻结。用未参与训练和选参的墙距、障碍形状、定位误差及新种子验收。以下为初始计分提案。

- **主指标为安全起身并续行的比例。** 在 12 秒恢复窗口内站稳，连续稳定 1 秒，无禁止碰撞、无人工扶正，随后在预设续行时限内到达下一路标且未再次跌倒。分母为全部登记初态，放弃、超时和人工复位都保留在内。
- **单独保留安全结果。** 区分正常撑地与柜壁碰撞，报告头部和舵机外壳冲击、异常持续受力、二次跌倒率、主动停止率。主动停止与危险碰撞分别计数。
- **同时记录运行成本。** 统计起身率、无障碍碰撞恢复率、恢复时间中位数和第 95 百分位、原任务完成率、每百次人工复位次数及人工分钟数。每小时有效实验数使用包含等待和复位的墙钟时间。
- **比较同一起点的差异。** 按姿态和布局列出各组成功数、总数及 95% Wilson 区间。比较 D 与 A 时，列出同一起点上仅 D 成功和仅 A 成功的数量，按配对种子估计差值区间。跨引擎时同时报告两边均通过的比例。

若 C 也无法优于 B，先检查动作库和选择目标。若 C 有明显改善而 D 没有，优先诊断可观测性。若 D 提高起身率，却增加危险接触或降低续行率，暂不接纳该版本。完整的视觉扩散规划器可待上述试验证明路径选择有收益后再评估。

### 6.2 检验训练流程能否改进下一项技能

[PROPOSAL] 依照 [RSI-018 的版本与实验记忆设计][r18]，从同一父策略启动两条训练流程。一条按固定比例采样，另一条根据上一轮失败类型补充场景或选择教师。限制两条流程的环境步数、候选次数、评价预算与人工时间，分别记录 GPU 小时、整轮用时和真机试验数。

冻结两条流程后，在未用于修改采样规则的新任务上比较达标成本，例如从通道恢复转到[双螺帽归拢前的近站恢复][r20]。在同一时限内未达标的运行也要保留。每轮按 `accepted`、`rejected`、`inconclusive` 或 `invalid` 记录决定，只有独立验收通过才更新基线。

若收益只出现在练过的墙距，证据限于当前场景。若能在新布局上提高安全续行率，可支持策略改进。若在后续新任务上还能稳定降低达标成本，才有依据进一步研究学习过程本身的改进。

## 7. 关联阅读与研究优先级

[DISCUSSION] 星级表示本次调研建议的研究先后次序，不代表已测性能。优先完成恢复与反馈闭环的小规模验证，其次研究新增传感器和规划网络的收益。

| 仓库已有研究 | 与 RISE 结合的切入点 | 优先级 |
|---|---|---|
| [RSI-010 商铺交错通道][r10] | 复用第三路标附近场景，验证靠墙起身及续行 | ★★★★★ |
| [RSI-018 让实验结果进入下一轮][r18] | 将恢复失败转化为新场景和可回退的版本决定 | ★★★★★ |
| [RSI-020 MicroDuck 六次仿真训练][r20] | 操作中断后核查物体状态，再继续原任务 | ★★★★★ |
| [RSI-024 Holosoma-Tracker][r24] | 比较身体预测、实际轨迹及定位误差 | ★★★★★ |
| [RSI-006 HG-DAgger][r06] | 保存人工接管的时间点和正确恢复示范 | ★★★★☆ |
| [RSI-019 LingBot-Touch][r19] | 研究接触反馈能否区分支撑与碰撞 | ★★★★☆ |
| [RSI-023 NDM Gym][r23] | 验证快速筛选能否保留高接触任务的候选排序 | ★★★★☆ |
| [RSI-022 嘴持球拍稳球][r22] | 研究失衡后的姿态恢复及持物限制 | ★★★☆☆ |

**建议按三个阶段推进。** 首先在 MicroDuck 仿真中比较恢复动作和方向选择，建立失败记录与独立复测。随后评估环境记忆与电子皮肤能否减少误判。最后再根据新增收益和推理成本，决定是否在机载计算平台上部署扩散模型。G1 的手臂支撑方式、关节配置和接触条件与 MicroDuck 差异很大，直接移植 G1 权重的优先级最低。

## 8. 证据索引

| 资料与版本 | 核查内容 |
|---|---|
| [RISE 项目仓库][repo] · [网页源码][sitecode]，`aef6857` | 作者、机构、公开资源、方法图、演示类别及代码发布状态 |
| [论文入口][paper] · [摘要转载，第 62 项][abstract] | 题名、编号、G1 平台及摘要所述研究范围。未核读论文全文 |
| [靠墙对照][wall] · [路径画面][path] · [无引导仿真结果][results] | 影像中不同恢复方式、指定与实际轨迹、成功率及峰值接触力 |
| [MicroDuck 运行时][robotd] · [地图][mapping] · [测距][filter]，`258add0` | 起身重试、重定位、射线方向及软件过滤规则 |
| [MicroDuck RL][velstand] · [接口][layout] · [接触奖励][contact] · [评测脚本][bench]，`5cb94ac` | VelStand 训练沿革、回滚、关节接口、接触分类及评测条件 |
| [本地几何复算脚本](tof_panel_check.py) | 四种静态板面位置及左右镜像检查。未执行策略训练或真机试验 |

[paper]: https://arxiv.org/abs/2610.30061
[abstract]: https://github.com/flyingbitac/daily-arXiv/blob/b8e40226c401f4190dddf9e52c76ace70877ed59/data/2026-10-22.md
[site]: https://osheraz.github.io/RISE/
[repo]: https://github.com/osheraz/RISE/tree/aef68578ac897561a61e0a2c126bd3b9c46e37d8
[sitecode]: https://github.com/osheraz/RISE/blob/aef68578ac897561a61e0a2c126bd3b9c46e37d8/index.html
[video]: https://osheraz.github.io/RISE/assets/rise_teaser_1080.mp4
[wall]: https://osheraz.github.io/RISE/#wall
[path]: https://osheraz.github.io/RISE/assets/rise_teaser_1080.mp4#t=72
[results]: https://osheraz.github.io/RISE/assets/rise_teaser_1080.mp4#t=112
[poster]: https://raw.githubusercontent.com/osheraz/RISE/aef68578ac897561a61e0a2c126bd3b9c46e37d8/assets/path.jpg
[methodimg]: https://raw.githubusercontent.com/osheraz/RISE/aef68578ac897561a61e0a2c126bd3b9c46e37d8/assets/method-v4.png
[method]: https://osheraz.github.io/RISE/#method
[velstand]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/docs/velstand_policy.md
[robotd]: https://github.com/pollen-robotics/microduck/blob/258add0bb8478a2bab06c63c3174f25282b2d797/docs/design/robotd-design.md#L704-L747
[battery]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/docs/velstand_policy.md#L295-L308
[rollback]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/docs/velstand_policy.md#L11-L19
[contact]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/src/mjlab_microduck/tasks/microduck_velstand_env_cfg.py#L49-L64
[layout]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/src/mjlab_microduck/layout.py#L1-L23
[tofd]: https://github.com/pollen-robotics/microduck/blob/258add0bb8478a2bab06c63c3174f25282b2d797/tof/src/main.rs#L1-L14
[rate]: https://github.com/pollen-robotics/microduck/blob/258add0bb8478a2bab06c63c3174f25282b2d797/tof/src/main.rs#L118-L122
[fov]: https://github.com/pollen-robotics/microduck/blob/258add0bb8478a2bab06c63c3174f25282b2d797/kinematics/src/tof.rs#L28-L36
[filter]: https://github.com/pollen-robotics/microduck/blob/258add0bb8478a2bab06c63c3174f25282b2d797/kinematics/src/tof.rs#L98-L205
[mapping]: https://github.com/pollen-robotics/microduck/blob/258add0bb8478a2bab06c63c3174f25282b2d797/docs/design/mapping-design.md#L143-L154
[bench]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/scripts/velstand_bench.py#L1-L19
[r06]: ../hg-dagger-research/hg-dagger-research.zh-CN.md
[r10]: ../ropedia-xperience-2/MicroDuck%E5%95%86%E9%93%BA%E4%BA%A4%E9%94%99%E9%80%9A%E9%81%93%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%8F%8C%E5%BC%95%E6%93%8E%E7%9B%B2%E6%B5%8B%E6%80%BB%E7%BB%93_20261119_093806.md
[r18]: ../%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5/%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5.zh-CN.md
[r19]: ../lingbot-touch-research/lingbot-touch-research.zh-CN.md
[r20]: ../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md
[r22]: ../duck-play-pingpang-rearch/README.md
[r23]: ../ndm-gym-research/ndm-gym-research.zh-CN.md
[r24]: ../holosoma-tracker-research/holosoma-tracker-research.zh-CN.md
