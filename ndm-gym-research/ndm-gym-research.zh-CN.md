---
document_id: "RSI-023"
title_zh: "NDM Gym 与 MicroDuck RSI 中文技术调研"
title_en: "NDM Gym for MicroDuck RSI: MuJoCo Warp, Training Compute, and VelStand Evaluation"
language: "zh-CN"
kind: "research_report"
evidence_as_of: "2026-12-01"
indexed_on: "2026-12-01"
---

# NDM Gym 与 MicroDuck RSI 中文技术调研

<!-- BEGIN GENERATED READING SUMMARY -->
## 阅读摘要 · Reading Summary

**核心问题：** NDM Gym 怎样用 MuJoCo Warp 的数据训练控制策略，对现有 MicroDuck RSI 训练能节省多少时间，又该怎样验证？

- [FACT] [AS_OF:2026-12-01] MuJoCo Warp 并行计算物理状态转移；NDM Gym 用这些数据拟合可微世界模型，并在短时预测中更新策略。MicroDuck 现有基线为 mjlab／MuJoCo Warp 与 PPO。
- [AUTHOR_REPORT] [AS_OF:2026-12-01] G1 的 40.2–42.4 倍来自单 A100、4,096 个并行环境的控制步吞吐量。MicroDuck VelStand v8 的仿真起身指标改善后，真机表现退步并回滚。
- [PROPOSAL] 从同一个 VelStand 检查点比较 PPO 微调与 NDM 辅助微调，衡量达到相同低速转向与回归指标的 GPU 小时、整轮时间和真机试验次数。

**适用边界：** 整理公开项目资料和上游报告。MicroDuck 接入与训练对照均为待验证方案，G1 的吞吐量和显存条件仅适用于对应基准。

**相关文档：** [RSI-016 SuperMimic 中文调研](../supermimic-research/supermimic-research.zh-CN.md)；[RSI-018 如何让一次实验的结果能成为下一次实验的输入](../%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5/%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5.zh-CN.md)；[RSI-020 MicroDuck 六次仿真训练：从单脚承重到双螺帽归拢投篮](../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md)；[RSI-021 SuperGPC 与 Robot RSI：CoLA、SuperMimic 和 Antigravity 中文调研](../supergpc-research/supergpc-research.zh-CN.md)

[返回总目录 · Research Index](../README.md)
<!-- END GENERATED READING SUMMARY -->

调研日期为 2026-12-01（新加坡时间）。本文依据 NDM Gym、MuJoCo 和 Pollen Robotics 的公开资料。MicroDuck 的接入与对照实验仍处于方案阶段。

**对 MicroDuck 最值得验证的用途，是让 RSI 每轮更快比较低层控制策略。** 可以先从 VelStand 检查点出发，测试低速原地转向。用原有 MuJoCo Warp 环境和真机评估候选，计算达到同等控制质量所需的整轮时间。

## 1. 研究问题与项目资料

Neural Dynamics Modeling Gym（NDM Gym）是一个可微动力学建模和控制训练框架。公开任务包括 Unitree G1 动作跟踪、灵巧手操作和四旋翼轨迹跟踪。本文核查的任务表覆盖这些平台，MicroDuck 适配需要另外实现。讨论中的 RSI 指机器人递归自我改进，关注如何让失败反馈改变后续训练方式，以及怎样验证这种改变能持续产生收益。 [NDM Gym 任务表][S1] · [物理 AI 递归自我改进综述][S10]

NDM Gym 代码采用 MIT 许可。LAFAN1 数据及其衍生资料、项目演示中的第三方素材按各自条款使用。 [项目许可说明][S12]

## 2. MuJoCo Warp、NDM 与策略训练

| 组件 | 在训练中的作用 |
|---|---|
| MuJoCo Warp（MJWarp） | 以 NVIDIA Warp 实现的 MuJoCo 物理仿真后端。它按模型计算关节运动、接触、摩擦和碰撞，适合在 NVIDIA GPU 上并行推进大量独立环境。 |
| MicroDuck 的 mjlab + PPO | mjlab 组织环境、观测、奖励和终止条件。PPO 使用物理仿真产生的经验更新控制策略。训练好的策略可导出 ONNX，在机器人端执行。 |
| NDM Gym 的世界模型 | 使用仿真器记录的状态和动作拟合下一状态。训练时从记录状态发起短时预测，并通过可微模型反向传播以更新策略。物理仿真器继续提供数据和闭环评估。 |
| RSI 外循环 | 保存失败条件，决定下一轮改动哪一项训练设置，用固定的留出评估比较候选与父版本，记录接受或回退的依据。 |

SuperTrack 用预测轨迹上的监督跟踪误差更新策略。SuperMimic 则反向传播预测奖励，并用价值网络估计短时预测范围以外的回报。MicroDuck 的速度指令任务已有奖励、终止和教师蒸馏设置，迁移时需要明确这些目标如何保留。 [MuJoCo Warp 官方文档][S2] · [NDM Gym 算法与训练循环][S3] · [MicroDuck 官方训练仓库][S7]

## 3. 上游结果、硬件与适用边界

[AUTHOR_REPORT] NDM Gym 在 G1 跟踪 40 段 LAFAN1 动作的任务上，报告了达到归一化回报 0.82 的平均时间。归一化回报以累计奖励除以理论最高奖励计算。训练主评估使用同一组 40 段动作，项目另有留出动作和推扰评估。计时从第 50 次迭代开始，前期编译、CUDA 图捕获和事后评估另计。 [训练计时与评估口径][S4] · [回报定义][S13]

| 硬件 | SuperTrack | SuperMimic |
|---|---:|---:|
| 1 张 A100 40 GB SXM4 | 4.13 ± 0.18 分钟 | 3.52 ± 0.30 分钟 |
| 4 张 A100 40 GB SXM4 | 1.47 ± 0.05 分钟 | 1.42 ± 0.09 分钟 |

[AUTHOR_REPORT] 一张 A100 上并行运行 4,096 个 G1 环境时，作者测得世界模型控制步吞吐量为 MuJoCo Warp 的 40.2–42.4 倍。RoboKit 三个示例的完整规划流程提速为 1.8–3.0 倍。MicroDuck 的数据采集、模型拟合、训练与验证占比需要另测，才能估算整轮节省多少时间。 [G1 吞吐量测试][S5] · [RoboKit 规划测试][S11]

[AUTHOR_REPORT] G1 无状态纠正的 128 步预测中，约九成轨迹触发了任务终止条件。另一组策略排序测试中，世界模型在无接触四旋翼任务上的排序与物理仿真高度一致，在 Adroit 开门任务中，接触变化后的偏差会颠倒部分策略排序。对 MicroDuck 的启示是，短时模型可以用于初筛，排序是否可靠应在脚地接触、打滑与摔倒等条件下单独测量。 [长时预测漂移][S6] · [策略排序实验][S14]

[FACT] NDM Gym 的 Python 库支持 CPU 小批量推理。官方 G1 完整训练流程使用 Linux、NVIDIA GPU 和支持 CUDA 12.6 或更新版本的驱动。 [安装要求][S9]

[AUTHOR_REPORT] 作者在单张 RTX 3090（24 GB 显存）上做过 G1 开发训练。显存峰值取决于任务、并行环境数、模型和训练批量。MicroDuck 可先用单卡和小批量测量峰值。 [RTX 3090 开发记录][S4] · [显卡规格][S15]

## 4. 对 Robot RSI 与 MicroDuck 的意义

[FACT] Pollen Robotics 的公开训练使用 mjlab、MuJoCo Warp 和 PPO，策略以 50 Hz 运行。VelStand 支持从训练检查点继续训练，并结合步行与起身教师、分阶段课程和粗糙地面／齿隙环境。官方 ONNX 接口有 61 维观测、14 维动作，并将观测归一化参数写入导出文件。 [MicroDuck 官方训练仓库][S7] · [公开训练检查点][S16] · [VelStand 训练记录][S8]

[AUTHOR_REPORT] 官方入门估计，4,096 个并行环境从头训练可用平地步态约需 1–2 小时。VelStand 微调的对照应从同一检查点计时。 [MicroDuck 训练入门][S7]

[AUTHOR_REPORT] VelStand 旧配方收到 1.0 rad/s 的原地转向指令时，大约只达到 0.45 rad/s。延长训练未能解决，团队随后从教师转向映射、转向奖励和命令采样着手，单独应用转向改动的实验版本在真机上转得更好。另一方面，VelStand v8 在随机关节姿态的仰躺起身仿真中由 73% 提升到 94%，真机整体表现却退步，官方随后恢复 v7 权重。 [VelStand 训练记录][S8] · [官方策略发布记录][S17]

[DISCUSSION] 这类案例适合把两项收益各自测量。第一项是在相同物理条件下复用世界模型，加快低速转向候选的短时训练或初筛。第二项是用失败记录改进下一轮的训练配方，例如增加低速转向样本，或改变教师映射。后者的收益需要对比固定训练配方与随反馈更新配方的结果。若瓶颈在重新采集真机数据、搭建场景或评估感知能力，动力学预测通常只能节省部分用时。 [物理 AI 递归自我改进综述][S10] · [Gated RSI 预印本][S18]

## 5. 建议实验与评价

[PROPOSAL] 先测试 VelStand 的低速原地转向，再扩展到跌倒恢复等多接触任务。

1. 固定父检查点、候选训练改动、目标转速、训练与留出条件、资源预算和验收标准。A 组使用现有的 PPO 与教师微调流程，B 组从同一检查点加入 NDM 短时预测。两组保留相同的任务定义和 ONNX 部署约定。
2. 从现有物理仿真记录里选取低速左转、右转、起转失败和直走跑偏片段。拟合时保留舵机延迟、电池压降、齿隙和脚地接触等会影响预测的状态。用留出起点检查预测误差和候选排序。若用 NDM 初筛，保留一部分被淘汰候选供 MuJoCo Warp 抽检，统计漏掉的合格策略。
3. 用同一批留出地面、电压和扰动条件评估候选。主指标为左右转向跟踪误差，回归指标为直走偏航、跌倒率和起身成功率。通过仿真验收的候选再与父策略进行真机对照。
4. 记录数据采集、拟合、训练和验证的总耗时、GPU 小时、峰值显存及真机试验次数。如果 B 组以更低成本达到相同的留出质量与真机回归标准，再将它纳入后续 RSI 轮次。若要验证训练方法能持续改进，另外保留固定训练配方的对照组。

## 6. 关联阅读

- 可微世界模型中的时间反向传播见 [RSI-016 SuperMimic 中文调研](../supermimic-research/supermimic-research.zh-CN.md)。
- 动作控制策略训练与技能复用见 [RSI-021 SuperGPC 与 Robot RSI 中文调研](../supergpc-research/supergpc-research.zh-CN.md)。
- RSI-018 提供实验结果如何进入下一轮的设计。RSI-020 记录 MicroDuck 接触操作在不同物理引擎上结果不同的实例。两篇链接见正文顶部的关联文档。

## 7. 证据索引

NDM Gym 的任务、训练、基准与安装资料固定到代码提交 `8059bbaf1f555432b7b27bb7f208586f3b584245`。MicroDuck 的训练和 VelStand 资料固定到 `0daab160d3fb1c2cbaba16a4a19052f36709dd9e`。下列结果依据各自项目的公开报告。

| 编号 | 来源 | 核查范围 |
|---|---|---|
| S1–S3 | [任务表][S1] · [MuJoCo Warp 文档][S2] · [训练循环][S3] | 平台、物理后端与策略更新 |
| S4–S6 | [训练计时][S4] · [吞吐量][S5] · [预测漂移][S6] | G1 的硬件、指标与计时口径 |
| S7–S9 | [MicroDuck 训练仓库][S7] · [VelStand 记录][S8] · [NDM 安装][S9] | 现有流程与硬件条件 |
| S10–S12 | [物理 AI RSI 综述][S10] · [RoboKit 规划][S11] · [许可][S12] | 外循环、全流程速度和第三方许可 |
| S13–S15 | [回报定义][S13] · [排序实验][S14] · [RTX 3090 规格][S15] | 指标、接触条件下的偏差与显存 |
| S16–S18 | [训练检查点][S16] · [发布记录][S17] · [Gated RSI][S18] | 热启动、版本回退和固定验证条件 |

[S1]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/docs/tasks.md
[S2]: https://mujoco.readthedocs.io/en/stable/mjwarp/index.html
[S3]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/docs/algorithms.md
[S4]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/README.md#training-speed
[S5]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/benchmarks/steel/results.md
[S6]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/benchmarks/ndm_drift/results.md
[S7]: https://github.com/pollen-robotics/microduck_rl/blob/0daab160d3fb1c2cbaba16a4a19052f36709dd9e/README.md
[S8]: https://github.com/pollen-robotics/microduck_rl/blob/0daab160d3fb1c2cbaba16a4a19052f36709dd9e/docs/velstand_policy.md
[S9]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/docs/installation.md
[S10]: https://arxiv.org/abs/2610.29677
[S11]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/benchmarks/robokit_ndm/results.md
[S12]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/NOTICE
[S13]: https://frank-zy-dou.github.io/ndm-gym/api/commands/#ndm_gym.evaluate
[S14]: https://github.com/Frank-ZY-Dou/ndm-gym/blob/8059bbaf1f555432b7b27bb7f208586f3b584245/docs/ranking.md
[S15]: https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3090-3090ti/
[S16]: https://huggingface.co/pollen-robotics/microduck-training
[S17]: https://huggingface.co/pollen-robotics/microduck-policies/tree/main
[S18]: https://arxiv.org/abs/2611.36868
