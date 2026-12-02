---
document_id: "RSI-024"
title_zh: "Holosoma-Tracker 与 Robot RSI 中文技术调研"
title_en: "Holosoma-Tracker for Robot RSI: Whole-Body Tracking, Teleoperation, and World-Frame Feedback"
language: "zh-CN"
kind: "research_report"
evidence_as_of: "2026-12-02"
indexed_on: "2026-12-02"
---

# Holosoma-Tracker 与 Robot RSI 中文技术调研

<!-- BEGIN GENERATED READING SUMMARY -->
## 阅读摘要 · Reading Summary

**核心问题：** Holosoma-Local 和 Holosoma-Global 如何控制 G1，真机结果能为 MicroDuck 的失败诊断与递归改进提供什么？

- [FACT] [AS_OF:2026-12-02] Holosoma 为 29 自由度 G1 以 50 Hz 输出关节目标。Local 跟踪机身坐标中的参考，Global 加入动捕或激光惯性里程计提供的世界位姿。
- [AUTHOR_REPORT] [AS_OF:2026-12-02] 四段真机动作的骨盆平均位置误差为 Local 59 cm、Global 动捕 6 cm、Global 里程计 13 cm。腕部朝向、腕部位置和任务成功率各有独立口径。
- [PROPOSAL] 在 MicroDuck 双螺帽归拢任务记录参考、实际路径和物体位移，用同起点试验比较世界位姿反馈与现有近站控制，再验证失败采样能否帮助下一项技能。

**适用边界：** 核查技术报告 v1、演示及固定版本发布资料。G1 数字为作者报告，MicroDuck 适配、世界位姿反馈和 RSI 对照仍待实测。

**相关文档：** [RSI-005 GMR 人体动作重定向与 MicroDuck 参考轨迹验收：中文技术调研](../gmr-research/gmr-research.zh-CN.md)；[RSI-013 NVIDIA SOMA Retargeter：人体动作到 MicroDuck 策略的技术调研](../soma-retargeter-research/soma-retargeter-research.zh-CN.md)；[RSI-016 SuperMimic 中文调研](../supermimic-research/supermimic-research.zh-CN.md)；[RSI-018 如何让一次实验的结果能成为下一次实验的输入](../%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5/%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5.zh-CN.md)；[RSI-020 MicroDuck 六次仿真训练：从单脚承重到双螺帽归拢投篮](../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md)；[RSI-023 NDM Gym 与 MicroDuck RSI 中文技术调研](../ndm-gym-research/ndm-gym-research.zh-CN.md)

[返回总目录 · Research Index](../README.md)
<!-- END GENERATED READING SUMMARY -->

调研日期为 2026-12-02（新加坡时间）。本文核对 Amazon FAR 技术报告 v1、项目演示与公开发布资料。G1 指标来自作者测试，MicroDuck 部分为待验证方案。

**Holosoma-Tracker 的价值在于把参考动作转成可重复的真机执行，并让开发者量化参考轨迹、实际动作和机身漂移之间的差异。** Local 适合遥操作和采集轨迹，Global 加入世界位姿反馈，适合复现动作和对准固定目标。在 MicroDuck 上，最值得借鉴的是用同起点复测定位失败原因，再把结果送入下一轮训练。

## 1. 研究问题与项目资料

截图指向 Amazon FAR 的 Holosoma-Tracker，目标平台是 29 自由度的 Unitree G1。画面右下角标注 “Teleop 1× speed”。在此类演示中，跟踪器接收操作者的参考动作并控制机器人。项目页另外给出了从录制参考重放的结果，以及用动捕或激光惯性里程计抑制机身漂移的展示。 [项目页与视频][S1] · [技术报告][S2]

## 2. 控制接口与训练机制

控制器每秒 50 次读取参考动作和机器人本体观测，输出 29 个关节位置目标，由底层 PD 跟踪。训练与部署对应的参考轨迹由动作重定向、遥操作录制或兼容的上层策略提供。两版读取当前参考和最多 **0.16 秒**之后的参考。实时遥操作的端到端延迟还包括人体姿态估计、在线重定向和传输。 [方法与部署接口][S2] · [模型卡][S5]

| 版本 | 参考坐标与观测 | 适用环节 |
|---|---|---|
| **Holosoma-Local** | 在以骨盆为原点、对齐机身朝向的坐标系跟踪关节和姿态。输入含关节角速度、惯性观测和短历史。 | 遥操作与示范采集，或由上层策略持续修正指令。相对姿态保持准确时，房间坐标中的平移误差仍可能累积。 |
| **Holosoma-Global** | 加入机身相对世界参考的平移误差及基座线速度。真机位姿来自动捕或 Super Odometry 的 LiDAR＋IMU 估计。 | 轨迹重放和面向固定物体的对准。训练过密集与五点等稀疏指令，公开推理入口使用密集全身指令。 |

两版主模型使用 PPO。Local 用编解码网络将参考动作压缩为运动表示，再结合自己的观测输出关节动作。训练对 14 个身体部位的姿态、速度和腕部等末端跟踪进行评分，并对超出关节限制和不期望接触施加惩罚。域随机化涵盖摩擦、部件质量、质心和关节偏置。训练采样会增加失败动作片段及其前段的练习机会。Global 的里程计版在训练中引入位姿噪声和缺失的样本，并用位姿有效标志作为输入。 [方法与附录 C][S2] · [训练与部署说明][S4]

Local 的训练动作来自 Bones-seed、HiPHI、AMASS、100STYLE 和 OMOMO。数据卡列出 **174,753 段、851.1 小时**，含左右镜像。部分动作由 GMR 的碰撞感知逆运动学和 SoMA 的身体对应关系重定向，再筛除自碰撞、穿地、关节越限等不合格片段。开源发布提供目录、来源和哈希，训练片段需从各数据源按其许可重建。 [训练数据卡][S6] · [报告第 4 节和附录 E][S2]

## 3. 真机和仿真结果

[AUTHOR_REPORT] 四段约 13.5–32 秒的 G1 真机参考动作中，Global 最清楚的收益是抑制骨盆位置误差。表中腕部位置为局部坐标误差，骨盆位置则按世界坐标计算。 [真机动作跟踪，表 3][S7]

| 控制器 | 骨盆平均位置误差 | 骨盆终点误差 | 局部腕部位置误差 | 腕部朝向误差 |
|---|---:|---:|---:|---:|
| Holosoma-Local | 59 cm | 115 cm | 33.0 mm | 11.9° |
| Holosoma-Global，动捕 | 6 cm | 6 cm | 32.9 mm | 5.1° |
| Holosoma-Global，Super Odometry | 13 cm | 12 cm | 36.0 mm | 6.1° |

项目页的一次放瓶重放报告约 1 cm 的物体落点误差。四段真机参考动作上的腕部局部位置误差仍在约 3 cm 量级。报告还指出，这批动作的仿真重放对身体姿态预测较好，对真机的机身漂移预测较弱。 [放瓶重放][S1] · [真机动作跟踪，表 3][S7]

[AUTHOR_REPORT] 四位操作者参与的三项真机抓放测试中，Holosoma-Local 成功率均为本组最高。操作者在采集前使用各跟踪器练习，测试时不知道运行的是哪一个。表中耗时只统计成功回合。 [真机遥操作，表 4][S8]

| 任务 | Local 成功率 | SONIC v1.1 人体姿态模式成功率 | 成功回合耗时，Local / SONIC |
|---|---:|---:|---:|
| 跪下抓放 | 72.6% | 71.3% | 22.2 / 20.8 秒 |
| 双手分类抓放 | 77.2% | 67.3% | 39.8 / 41.4 秒 |
| 四罐排列 | 85.2% | 82.5% | 66.2 / 40.1 秒 |

[AUTHOR_REPORT] 仿真使用固定协议对比九个公开 G1 基线，并审计训练和评测动作的重叠。HumanTracker 的 2,500 段评测中，Local 完成率为 90.3%，Global 密集指令版为 82.9%。跟踪误差会按失败前的帧计算，因此需要结合完成率判断策略。真机轨迹跟踪只覆盖四段动作，跨系统对比也受到各自训练语料差异的影响。 [评测协议、表 2 与局限][S2]

## 4. 开源范围与算力

[FACT] 作者公开了训练配置、重定向、部署和评测代码。v1.0 提供 Local、实验性 FastSAC、Global 动捕和 Global Super Odometry 共四个 ONNX 文件。ONNX 元数据携带关节顺序、PD 增益、动作尺度与观测布局。发布分支的评测工具可以在 CPU 上运行论文的仿真评测流程。仓库代码为 Apache-2.0，模型卡在核查版本中把检查点许可标为待公布。 [训练代码][S4] · [ONNX 发布][S3] · [模型卡][S5] · [评测工具][S9]

[AUTHOR_REPORT] 主 PPO 版 Local 在 IsaacSim 上用了 64 张 L40S，约 **6,000 GPU 小时**。论文的实验版 Holosoma-SM 用 SuperMimic 在 MuJoCo Warp 上以一张 L40S 训练 **36 小时**，在部分 MotionDecode 动作上的姿态误差更低，HumanTracker 完成率则为 **84.9%**。两种训练配方在采样、终止条件和动作增强等方面有差异。该结果适用于对应仿真指标，证明真机收益仍需要配对验证。 [SuperMimic 实验与附录 C 表 S4][S2]

## 5. 对 Robot RSI 与 MicroDuck 的意义

[DISCUSSION] 一条可复用的改进链是保存参考和真实执行轨迹，按失败原因选择下一轮数据。位置偏差累积时，优先检查世界位姿和机身跟踪。机身到位而脚或喙偏离目标时，检查末端轨迹和控制。动作跟得准仍未完成任务时，再查规划、摩擦或碰撞模型。这样可把真实反馈变成可测试的改动。Cléo 式教师纠错可以用于在失败状态生成补救轨迹，NDM 或 SuperMimic 适合在短时预测和训练成本确实构成瓶颈时做独立对照。 [Cléo 的迭代方法][S12] · [物理 AI 的 RSI 评价框架][S13]

[PROPOSAL] 使用已有 **200 mm 双螺帽归拢**任务，先定位近站阶段失败是否与机身漂移有关。G1 权重对应 29 个关节。MicroDuck 试验使用自身的控制器、传感数据和动作约定。 [MicroDuck 训练与部署][S10] · [双螺帽任务记录][S11]

1. 保留现有 MicroDuck 运动控制和任务判据。为每个回合记录参考机身路径、脚／喙轨迹、实际估计、位姿有效性和螺帽位移，按时间戳关联失败前的窗口。
2. 对同一批留出的起点、螺帽摆向和地面条件，比较现有近站控制与加世界位姿反馈的版本。仿真先加入符合部署条件的定位噪声、延迟及短暂丢失；真机有可用的外部定位后再复测。
3. 同时记录机身终点漂移、脚／喙目标误差、归拢成功率、异常接触和人工干预次数。如果位置反馈降低了机身误差，任务成功率仍未改善，就从失败回放里寻找其它解释。
4. 对比固定采样与按失败原因补充训练轨迹的流程。两组保持相同的采集和评估预算，并在后续一项留出技能上重用同一套失败处理方法，检验它能否让后续训练更快。

## 6. 关联阅读

- 人体动作如何变成机器人参考轨迹，可参阅 [RSI-005 GMR 与参考轨迹验收](../gmr-research/gmr-research.zh-CN.md) 和 [RSI-013 SOMA Retargeter](../soma-retargeter-research/soma-retargeter-research.zh-CN.md)。
- 可微动力学训练、算力比较和失败筛选，可参阅 [RSI-016 SuperMimic](../supermimic-research/supermimic-research.zh-CN.md) 和 [RSI-023 NDM Gym 与 MicroDuck RSI](../ndm-gym-research/ndm-gym-research.zh-CN.md)。
- MicroDuck 脚地接触、同起点比较和跨引擎差异，可参阅 [RSI-020 六次仿真训练](../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md)。

## 7. 证据索引

技术报告固定到 arXiv v1，代码与模型卡固定到 Holosoma 提交 `7f6bfc2876c1db8c4f280d9d4ea78c275b6fbb77`，权重发布标记为 `holosoma-tracker-v1.0`。

| 编号 | 来源 | 核查内容 |
|---|---|---|
| S1–S2 | [项目页][S1] · [技术报告 v1][S2] | 演示来源、控制接口、训练、评测与局限 |
| S3–S6 | [权重发布][S3] · [训练代码][S4] · [模型卡][S5] · [数据卡][S6] | 发布范围、训练预算、许可和数据重建 |
| S7–S9 | [真机动作跟踪][S7] · [真机遥操作][S8] · [仿真评测工具][S9] | 真机指标、操作者条件及可复现的仿真入口 |
| S10–S13 | [MicroDuck 公开训练][S10] · [双螺帽实验][S11] · [Cléo][S12] · [物理 AI RSI 评价框架][S13] | MicroDuck 接口、现有证据和实验闭环 |

[S1]: https://amazon-far.github.io/holosoma-tracker/
[S2]: https://arxiv.org/html/2611.40248v1
[S3]: https://github.com/amazon-far/holosoma/releases/tag/holosoma-tracker-v1.0
[S4]: https://github.com/amazon-far/holosoma/blob/7f6bfc2876c1db8c4f280d9d4ea78c275b6fbb77/src/holosoma_tracker/README.md
[S5]: https://github.com/amazon-far/holosoma/blob/7f6bfc2876c1db8c4f280d9d4ea78c275b6fbb77/src/holosoma_tracker/MODEL_CARD.md
[S6]: https://github.com/amazon-far/holosoma/blob/7f6bfc2876c1db8c4f280d9d4ea78c275b6fbb77/src/holosoma_tracker/holosoma_tracker/data/DATASET_CARD.md
[S7]: https://arxiv.org/html/2611.40248v1#S7.SS1
[S8]: https://arxiv.org/html/2611.40248v1#S7.SS2
[S9]: https://github.com/amazon-far/holosoma/blob/7f6bfc2876c1db8c4f280d9d4ea78c275b6fbb77/src/holosoma_tracker/holosoma_tracker/eval/README.md
[S10]: https://github.com/pollen-robotics/microduck_rl
[S11]: ../antigravity-robotics-plugin-research/microduck-training-20261123-25/06-m8-200mm/README.md
[S12]: https://cleo.blog/
[S13]: https://arxiv.org/abs/2610.29677
