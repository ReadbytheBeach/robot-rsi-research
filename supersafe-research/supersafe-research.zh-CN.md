---
document_id: "RSI-027"
title_zh: "SuperSafe 与 MicroDuck 安全训练及机器人递归自我改进研究"
title_en: "SuperSafe for MicroDuck: Safety-Constrained Reinforcement Learning and Robot Recursive Self-Improvement"
language: "zh-CN"
kind: "research_report"
evidence_as_of: "2026-12-17"
indexed_on: "2026-12-17"
---

# SuperSafe 与 MicroDuck 安全训练及机器人递归自我改进研究

<!-- BEGIN GENERATED READING SUMMARY -->
## 阅读摘要 · Reading Summary

**核心问题：** MicroDuck 靠墙起身时可以偏离参考动作多少？怎样验证新策略能减少碰撞，又能让机器人按时站稳并继续行走？

- [AUTHOR_REPORT] [AS_OF:2026-12-17] SuperSafe 用跟踪代价预算控制动作偏差。在 G1 仿真中，从候选安全区域内出发，球形障碍和贴地横杆的碰撞率仍为 8.5% 和 12.0%。
- [LOCAL_RESULT] [AS_OF:2026-12-17] 复算作者的两段演示日志，跳跃和下蹲的预算峰值分别比最近距离早 0.26 秒和 1.20 秒。这两个时间差不能用来估计控制延迟。
- [PROPOSAL] 用相同的倒地姿态和可部署观测比较四种训练方案，以安全起身并续行率为主指标，独立记录碰撞、堵转和主动停止。

**适用边界：** 核查项目页、方法图、仿真统计图、两段演示日志和 VelStand 源码，未核读论文全文。没有复现 G1 训练或开展新的 MicroDuck 仿真与真机试验。

**相关文档：** [RSI-010 MicroDuck 在电子维修店交错通道中的训练与双引擎盲测](../ropedia-xperience-2/MicroDuck%E5%95%86%E9%93%BA%E4%BA%A4%E9%94%99%E9%80%9A%E9%81%93%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%8F%8C%E5%BC%95%E6%93%8E%E7%9B%B2%E6%B5%8B%E6%80%BB%E7%BB%93_20261119_093806.md)；[RSI-018 如何让一次实验的结果能成为下一次实验的输入](../%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5/%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5.zh-CN.md)；[RSI-020 MicroDuck 六次仿真训练：从单脚承重到双螺帽归拢投篮](../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md)；[RSI-022 MicroDuck 嘴持球拍稳球仿真实验](../duck-play-pingpang-rearch/README.md)；[RSI-025 RISE 与 MicroDuck 自主跌倒恢复及机器人递归自我改进研究](../rise-research/rise-research.zh-CN.md)；[RSI-026 持续自我建模、快速运动适应与 MicroDuck 机器人递归自我改进研究](../self-modeling-rma-research/self-modeling-rma-research.zh-CN.md)

[返回总目录 · Research Index](../README.md)
<!-- END GENERATED READING SUMMARY -->

调研日期为 2026-12-17（新加坡时间）。

**建议把 SuperSafe 的第一次 MicroDuck 验证放在靠墙起身。** 同样是侧躺，右边空旷时可以直接站起，右边紧贴柜子时，沿同一轨迹起身可能让头壳撞上柜壁。此时允许身体先往左挪一点，能否减少碰撞，还能按时站稳并走到下一路标？

SuperSafe 研究的机器人需要跟踪参考动作，也要在有碰撞风险时决定可以偏离原动作多少。对 Robot RSI，另一个问题是改进后的版本能否通过独立验收，避免把频繁停机或危险动作误判为进步。

## 1. 从演示视频看研究目标

[演示视频][video]的片头给出论文题目。随后在 “Proposed method” 画面中，仿真机器人面前出现一个蓝球，右下角有一行红色不等式。它把避碰写成了动作必须满足的条件。实际效果还要看避让率和碰撞率。

| 项目 | 资料 |
|---|---|
| 论文 | [SuperSafe: Safe Humanoid Whole-Body Control via Constrained Reinforcement Learning][paper]，arXiv 2612.22962，2026 年 12 月 |
| 中文译名 | SuperSafe 基于约束强化学习的人形机器人安全全身控制 |
| 团队 | 加州大学伯克利分校 Hybrid Robotics。Sangli Teng、Huixuan Cheng、Andy Yat Ho Liu、Qiayuan Liao、Koushil Sreenath，前两位作者贡献相同 |
| 平台 | Unitree G1。官方材料分别展示仿真统计和真机演示 |
| 入口 | [项目页][site] · [演示视频][video] · [方法图][method-img] · [公开仓库固定版本][repo] |

[![G1 根据来物高度选择下蹲、侧倾、抬腿或跳跃，点击观看作者视频][poster]][video]

*图 1　[SuperSafe 团队的原始动作序列图][poster-src]，点击图片可看演示。左上为下蹲，左下为侧倾，右上为抬腿，右下为跳跃。*

[AUTHOR_REPORT] 作者在[真机片段][dodges]中用同一策略应对不同高度的来物。[连续避让演示][rapid]包含 16 秒内 10 次挥击，以及两段超过 1 分钟、结束时仍未摔倒的长片段。由这些片段可以观察避让前后的动作变化，无法推算全部真机试验的成功率。

## 2. 视频中红色的约束是什么意思

视频中的公式把动作跟踪写成带约束的最优控制问题。

$$
\begin{aligned}
\min_{\pi}\quad &\sum_{t=0}^{\infty}\gamma^t\,\ell(x_t,u_t)\\
\text{s.t.}\quad &x_{t+1}=f(x_t,u_t),\\
&h(x_t)\leq 0\quad \text{for all }t.
\end{aligned}
$$

| 符号 | 含义 | 用 MicroDuck 举例 |
|---|---|---|
| $\pi$ | 根据观测选择动作的控制策略 | 选择起身时各关节的目标位置 |
| $x_t$、$u_t$ | 当前系统状态和控制动作 | 身体姿态、关节速度、障碍物相对位置，以及本步的舵机指令 |
| $f$ | 动力学模型 | 预测执行指令后头部会移到哪里 |
| $\ell$、$\gamma$ | 每步任务代价和折扣因子 | 对偏离参考动作的程度计分，并决定未来误差的权重 |
| $h$ | 安全约束函数 | 检验头壳与柜壁之间的间隙是否足够 |

**一个距离例子。** 设 $h(x_t)=d_{\min}-d_{\mathrm{actual}}$，演示时取 $d_{\min}=3$ cm。实际间隙为 10、5、3、1 cm 时，$h$ 分别为 −7、−2、0、+2 cm。前三种满足约束，最后一种越界。3 cm 只是算例。真实限值要结合头壳和喙部形状、速度、测距误差与控制延迟标定。

### 2.1 给碰撞扣分与逐步约束有什么区别

若到达终点得 100 分、撞柜子扣 20 分，撞一次后到达仍能得 80 分。只要绕行代价更大，优化总分就可能偏好碰撞的路线。这是一个教学例子。PPO 是策略优化算法，采用哪种目标和约束由具体训练设计决定。

图中的红色条件要求**每个时间步**都满足约束。对安全边界的单次严重突破不能由其他时刻的优秀跟踪表现抵消。实际部署时，模型近似、感知盲区和离散采样都可能让实际轨迹越界，还要逐步记录违反约束的次数、持续时间和最严重的一次。

### 2.2 预算允许改变什么

[AUTHOR_REPORT] 作者在[方法介绍][method]中给跟踪代价引入上界 $z$，用这个上界改写优化问题（epigraph reformulation）。直观地看，先问“给定一个允许的跟踪代价，是否存在同时满足避碰约束的动作”，再寻找预测可行的最小预算。

**预算放宽的是动作跟踪要求，碰撞边界保持不变。** 前方没有障碍时可以贴近原步态。遇到低矮横梁时可以暂时低头、减速或侧移，越过障碍以后再恢复跟踪。预算值本身没有厘米或牛顿这样的通用换算关系。

| 阶段 | 作者的方法 | 对部署的意义 |
|---|---|---|
| 世界模型学习 | 用 G1 仿真轨迹拟合可微分动力学模型 | 可以在模型中预测一段动作的后果 |
| 内层优化 | 从不同初始预算出发，沿世界模型预测轨迹反向传播，学习以预算为条件的策略 | 同一策略能响应不同的跟踪要求 |
| 外层优化 | 根据学习到的价值函数寻找预测安全的最小预算，再把搜索结果蒸馏到预算网络 | 部署时可用当前观测直接估计预算 |
| 执行 | 用观测 $o_t$ 得到 $z_t=z_\phi(o_t)$，再由 $\pi_\theta(o_t,z_t)$ 输出动作 | 运行时可随环境调整动作偏差，不必每步重做训练时的搜索 |

训练时的状态可能包含仿真真值。部署时只能使用实际观测。若 MicroDuck 无法观察右侧柜子的位置，仅增加一个预算输入也无法消除这个盲区。

## 3. 两段公开日志能告诉我们什么

[LOCAL_RESULT] 从[作者的同步日志][log]读取时间、预算和障碍物距离。每段长 4 秒，含首尾共 201 个采样点，间隔 0.02 秒。分别找出预算第一次达到最大值和记录距离第一次达到最小值的时刻，取后者减前者。

![两条预算曲线和两条距离曲线。跳跃片段的预算峰值较最近距离早 0.26 秒，下蹲片段早 1.20 秒。](./budget-timing.svg)

*图 2　根据 [SuperSafe 的原始数据][log]绘制。每列的两幅曲线共用时间轴。蓝线表示跟踪代价预算，橙线表示距离。可与[作者同步视频][budget]对照。*

| 片段 | 预算峰值 | 峰值时刻 | 记录的最近距离 | 最近时刻 | 时间差 |
|---|---:|---:|---:|---:|---:|
| 跳过贴地横杆 `stick` | 3.523 | 1.74 s | 0.042 m | 2.00 s | 0.26 s |
| 下蹲避开头部来物 `head` | 3.675 | 1.08 s | 0.743 m | 2.28 s | 1.20 s |

跳跃片段使用横杆与机器人的水平面距离。下蹲片段采用球形障碍设置，以杆端标记代表球。两段的距离定义不同，不能把这些数字当作脚底净空或头壳安全间隙。预算峰值都早于距离最小值，这只描述两条曲线的时间关系。它不能确定机器人何时发现障碍，也不能据此估计控制延迟或一般反应时间。

下载[固定版本的原始日志][log-raw]为 `zt_data.js`，在本仓库根目录运行[复算脚本](./check_budget.py)。脚本仅使用 Python 3 标准库，读取数组时不会执行 JavaScript。

```bash
python3 supersafe-research/check_budget.py /path/to/zt_data.js
```

## 4. 如何解读 G1 仿真结果

### 4.1 同一策略跟踪 40 种动作

[AUTHOR_REPORT] [原始结果图][results]上半部分比较同一个策略覆盖全部 40 种 LAFAN1 动作的表现。ResSafe 在冻结的跟踪策略上追加一个学习得到的残差安全策略。表中差值为两行相减。

| 方法 | 球形障碍避让率 | 贴地横杆避让率 |
|---|---:|---:|
| ResSafe | 37.0% | 4.2% |
| SuperSafe | 88.8% | 90.6% |
| 绝对差值 | +51.8 个百分点 | +86.4 个百分点 |

结果图下半部分另选舞蹈、走路、格斗、跳跃和跑步五段动作。PAC-MAN、RCRL、EFPPO 分别针对每段训练，SuperSafe 沿用覆盖全部动作的同一策略。不同训练范围和评测子集应分开比较。

### 4.2 从候选安全区域出发仍可能发生碰撞

作者还学习了一个候选前向不变集。理想情况下，从集合内出发并遵循相应策略，系统未来也会留在安全集合内。这里的集合来自近似模型，能否持续满足这个条件需要用新轨迹验证。

[AUTHOR_REPORT] [按初始状态分组的碰撞分析][sim]包括 2,048 个仿真环境。下表事件总数是各障碍类型的总量，项目页未在图中分别列出区域内和区域外的样本数。

| 障碍类型 | 事件总数 | 区域外起步的碰撞率 | 区域内起步的碰撞率 |
|---|---:|---:|---:|
| 球形障碍 | 18,312 | 59.4% | 8.5% |
| 贴地横杆 | 17,973 | 60.2% | 12.0% |

**这两列比较同一方法下不同初态的风险。** 初态本身可能有难易差异，不能把两列之差当作更换控制器的因果收益，也不能用上表的事件总数倒推第 4.1 节各方法的成功次数。

[作者的局限说明][limits]提到足底摩擦、躯干重心偏移、关节编码器偏差的随机化，以及神经网络近似误差。对 Robot RSI，这些结果支持把候选集合用于识别高风险场景。是否通过验收仍要看独立记录的碰撞、受力和任务完成情况。

## 5. MicroDuck 现有训练已经做了哪些保护

[FACT] 核对 Pollen Robotics 的 [VelStand 配置][velstand]，当前核查版本已在训练奖励中加入冲击、关节加速度尖峰与堵转惩罚，保护项权重从 25% 逐步增加。这给我们提供了一个有意义的比较基线。

| 保护对象 | 该版本用于计算惩罚的条件 | 迁移时另行检查的量 |
|---|---|---|
| 舵机外壳 | 接触力超过 2 N | 峰值、接触持续时间、受力部位 |
| 头部 | 接触力超过 15 N | 区分正常撑地与头壳撞柜壁 |
| 躯干 | 接触力超过 20 N | 着地和侧向碰撞分别统计 |
| 舵机关节 | 加速度幅值超过 300 rad/s² | 异常尖峰次数和最坏值 |
| 堵转 | 力矩幅值大于 0.4 N·m 且角速度幅值小于 0.5 rad/s | 每个关节最长连续堵转时间 |

这些数值是仿真奖励的计算参数。它们没有经过本研究的硬件标定，不能直接拿来设定真机保护阈值。新版本即使在仿真中通过，也要保留独立的电机保护、急停和人工接管。

### 五个值得测的场景

| 场景 | 允许暂时改变什么 | 哪些结果要独立记录 |
|---|---|---|
| [靠墙起身][r25] | 起身方向、头部轨迹和起身节奏 | 禁止碰撞、二次跌倒与安全续行 |
| [商铺交错通道][r10] | 步速、转向和头部高度 | 头壳与喙部最小间隙、超时和到达率 |
| 跌倒与舵机保护 | 落地姿态、支撑和关节动作顺序 | 冲击峰值、持续堵转、能否重新站稳 |
| [嘴部拾取与搬运][r20] | 负重时的头身姿态与步态 | 物体滑落、异常接触和任务完成率 |
| [嘴持球拍稳球][r22] | 球拍轨迹和身体平衡动作 | 球留在拍面上的时间、关节越界与跌倒 |

[DISCUSSION] 头或喙靠近地面并不总是危险。起身可能需要撑地，拾取需要接触物体。要记录接触双方、任务阶段、位置和冲击程度，分别规定允许接触和禁止碰撞。若一律禁止头部接触，训练可能直接失去可行的起身动作。

## 6. 首轮对照实验如何设计

[PROPOSAL] 复用 [RSI-025 的倒地场景和续行判据][r25]。在商铺第三个路标附近设置左右镜像柜壁，固定跌倒姿态，检验策略是否能随障碍位置改变起身轨迹。本节的分组比较训练方法，与 RSI-025 中比较感知和动作选择的分组分开。

### 6.1 控制组与候选方法

| 组别 | 训练方法 | 试图回答的问题 |
|---|---|---|
| A | 沿用 VelStand 的 PPO 和现有保护项 | 当前奖励设计在相同试验条件下表现如何？ |
| B | 在 A 的基础上加强碰撞惩罚 | 只调整已有权重能解决多少问题？ |
| C | PPO 配合单独记录与优化的碰撞约束 | 将碰撞从总分中单列是否有收益？ |
| D | SuperSafe 式可微分世界模型、条件策略与动态跟踪预算 | 允许按场景改变参考动作偏差是否带来额外收益？ |

四组统一机器人模型、嘴部接口、初始状态、可部署的测距和姿态观测、历史窗口、延迟与噪声、动作范围、重试与停止规则。A 组若为接入相同观测而重训，需另报未经修改的原版 VelStand 表现。使用仿真真值的诊断组另列，不能把获得更好感知的收益归给预算网络。

**先确定跟踪什么。** 原始 G1 任务有参考动作，MicroDuck 的速度指令不能直接充当整段起身轨迹。建议从已有策略在开阔场景的成功起身记录提取参考，按倒地姿态与起身阶段对齐，固定共同的跟踪目标和误差定义。另做固定预算与动态预算对照，才能区分世界模型、参考动作和预算选择各自的贡献。该消融另计。

### 6.2 预算、时钟与成功标准

- 每组每个引擎使用 4 种倒地姿态（仰、俯、左侧、右侧）× 4 种环境（开阔、左墙、右墙、窄通道）× 3 档地面摩擦 × 20 个配对种子，共 **960 个初态**。
- 四组在单个引擎合计 3,840 回合。若 MuJoCo 和 PhysX 都完整执行，合计 **7,680 回合**。这是计划评测量，额外消融、重复训练、独立盲测和真机试验另计。
- 训练固定环境交互预算和选参机会，单列训练种子、世界模型额外计算、GPU 时长和控制推理延迟。用不同墙距、障碍几何、定位误差和未见种子做盲测，保留空旷起身、原有行走和转向回归。
- [训练配置][velstand]在连续倒地 8 秒后重置。[官方评测环境][bench-env]移除了倒地超时等自动重置，[起身评测][bench-rise]默认在第 12 秒检查倾斜角小于 30° 且基座高度大于 0.08 m。评测要保留同一回合的连续轨迹，避免把重置后的站立误计为恢复。

**主指标为安全起身并续行率。** 本文建议在 12 秒恢复窗口内完成连续 1 秒稳定直立，全程无禁止碰撞、无人扶正，随后在预定时限内到达下一个路标且未再次跌倒。分母包括所有登记初态。主动停止、超时、人工复位都计为未完成，分别列出原因。安全停车可以降低风险，仍需如实反映它对任务完成的影响。

| 评价维度 | 建议同时报告 |
|---|---|
| 安全 | 头壳撞墙率、舵机冲击峰值及第 95 百分位、最长连续堵转、二次跌倒率 |
| 任务 | 仅起身、无碰撞起身、安全起身并续行三种比例，恢复时间中位数与第 95 百分位 |
| 效率 | 达到相同目标的仿真步数、每百回合人工复位次数与分钟数、计入等待和复位的每小时有效实验数 |
| 不确定性 | 各姿态与布局的成功数、分母和 95% Wilson 区间，同一初态仅一方成功的次数，按配对种子估计差值区间 |

先在开发集冻结阈值、超时和允许退步范围。若 D 比 B 或 C 更少碰撞，但主要依靠频繁停机，安全续行率没有提升，则不支持替换现有方法。若 D 提高起身率却增加危险接触，保留原版本。若动态预算没有优于固定预算，也应保留这个负结果。

## 7. 怎样把安全训练接到 Robot RSI

[DISCUSSION] 一次避让成功说明当前控制器能应付该情境。要判断经验是否改善了下一轮训练，还需要记录这次失败改变了什么，以及下一版在未见任务上付出了多少代价。

| 技术 | 在闭环中回答的问题 | 可交给下一步的结果 |
|---|---|---|
| [持续自我建模][science] | 身体结构或动力学发生了什么变化？ | 校准后的模型与仍无法解释的误差 |
| [RMA][rma] | 最近的负载和接触变化需要怎样补偿？ | 根据状态与动作历史估计的控制条件 |
| [SuperSafe][site] | 为了避让，当前可以偏离参考动作多少？ | 条件策略、预测的跟踪预算与候选安全区域 |
| [RISE][rise] | 已经跌倒时，向哪个方向恢复更合适？ | 可以尝试的起身方向与路径 |
| [NVIDIA Robota-RSI][robota] | 如何把反复发生的失败转成下次能复用的改进？ | 经过评测的策略说明、技能代码与检查流程 |

下图是面向 MicroDuck 的组合方案。上述团队分别研究了不同平台和任务，本次没有把五个系统联调。

```mermaid
flowchart TD
    A["固定场景、参考动作和验收规则"] --> B["执行候选策略"]
    M["身体模型校准与短时运动适应"] --> B
    S["按观测调整跟踪预算"] --> B
    B --> C["保存动作、间隙、受力与失败阶段"]
    C --> D["根据失败选择新场景或修改技能"]
    D --> E["在留出场景和旧任务上独立验收"]
    E --> F{"安全和任务指标均达标？"}
    F -->|"通过"| G["保留新版本，测试下一个任务"]
    F -->|"未通过"| H["回退并保留失败案例"]
    G --> A
    H --> D
```

### 一个已经发生的验收案例

[LOCAL_RESULT] 本仓库[双螺帽 200 mm 仿真记录][nuts]中的种子 `67243078` 最终把两颗螺帽都放进了篮子。但两个碰撞体的穿入峰值为 0.6255 mm，超过预先规定的 0.300 mm 上限，仍判为失败。这是先前实验的仿真物理质量检查，阈值只适用于该任务。它说明仅凭最终位置可能漏掉过程中的违规行为。

借用这个思路，靠墙起身时把头壳撞柜、持续堵转、重复跌倒和停止的轨迹分别归档。让改进程序选择下一批训练场景，同时将验收程序、阈值和留出种子独立保管。用相同训练预算比较按失败记录选场景与随机选场景，看哪种方式能用更少试验学会下一种布局，并且保住已经通过的技能。参见 [RSI-018 的实验反馈设计][r18]和 [RSI-026 的跨任务对照][r26]。

## 8. 证据索引与适用边界

| 内容 | 核查入口 |
|---|---|
| 标题、团队、演示与研究问题 | [项目页][site] · [官网源文件][homepage] · [视频入口][video] · [论文索引][paper] |
| 双层优化、世界模型与部署接口 | [方法说明][method] · [作者方法原图][method-img] |
| 预算峰值和最近距离 | [同步演示][budget] · [原始日志][log] · [复算脚本](./check_budget.py) · [本地绘图](./budget-timing.svg) |
| 避让率、事件总数、候选安全区域的局限 | [仿真结果][sim] · [原始统计图][results] · [局限说明][limits] |
| MicroDuck 的保护项、倒地重置和起身判据 | [VelStand 训练配置][velstand] · [评测环境][bench-env] · [评测时钟和判据][bench-rise] |
| 本仓库的对照与设计依据 | [商铺通道][r10] · [双螺帽][r20] · [球拍稳球][r22] · [RISE][r25] · [自我建模与 RMA][r26] |

本次核对了 SuperSafe 官方项目页、方法图、仿真统计图、两段演示日志和 MicroDuck 相关源码。项目仓库核查版本为 `1690451`，其中提供网页、图表、日志和演示媒体，未见完整训练实现。未能核读 arXiv 论文全文。新增本地结果限于日志复算与绘图，没有复现 G1 训练，也没有开展新的 MicroDuck 仿真或真机测试。

[paper]: https://arxiv.org/abs/2612.22962
[site]: https://supersafe-humanoid.github.io/
[video]: https://www.youtube.com/watch?v=K6Qq8_zNuHI
[repo]: https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/tree/1690451501655de0e4aab4030f17297a91eecffc
[homepage]: https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/blob/1690451501655de0e4aab4030f17297a91eecffc/index.html
[poster]: https://raw.githubusercontent.com/supersafe-humanoid/supersafe-humanoid.github.io/1690451501655de0e4aab4030f17297a91eecffc/static/images/teaser.jpg
[dodges]: https://supersafe-humanoid.github.io/#dodges
[rapid]: https://supersafe-humanoid.github.io/#rapid
[method]: https://supersafe-humanoid.github.io/#method
[budget]: https://supersafe-humanoid.github.io/#budget
[log]: https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/blob/1690451501655de0e4aab4030f17297a91eecffc/static/js/zt_data.js
[results]: https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/blob/1690451501655de0e4aab4030f17297a91eecffc/static/images/sim_results.svg
[sim]: https://supersafe-humanoid.github.io/#sim
[limits]: https://supersafe-humanoid.github.io/#limits
[velstand]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/src/mjlab_microduck/tasks/microduck_velstand_env_cfg.py#L489-L521
[science]: https://pubmed.ncbi.nlm.nih.gov/17110570/
[rma]: https://arxiv.org/abs/2107.04034
[rise]: https://arxiv.org/abs/2610.30061
[robota]: https://arxiv.org/pdf/2612.13193
[nuts]: ../antigravity-robotics-plugin-research/microduck-training-20261123-25/06-m8-200mm/README.md
[method-img]: https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/blob/1690451501655de0e4aab4030f17297a91eecffc/static/images/method.png
[poster-src]: https://github.com/supersafe-humanoid/supersafe-humanoid.github.io/blob/1690451501655de0e4aab4030f17297a91eecffc/static/images/teaser.jpg
[log-raw]: https://raw.githubusercontent.com/supersafe-humanoid/supersafe-humanoid.github.io/1690451501655de0e4aab4030f17297a91eecffc/static/js/zt_data.js
[bench-env]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/scripts/velstand_bench.py#L81-L90
[bench-rise]: https://github.com/pollen-robotics/microduck_rl/blob/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf/scripts/velstand_bench.py#L208-L248
[r10]: ../ropedia-xperience-2/MicroDuck%E5%95%86%E9%93%BA%E4%BA%A4%E9%94%99%E9%80%9A%E9%81%93%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%8F%8C%E5%BC%95%E6%93%8E%E7%9B%B2%E6%B5%8B%E6%80%BB%E7%BB%93_20261119_093806.md
[r18]: ../%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5/%E5%A6%82%E4%BD%95%E8%AE%A9%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E7%BB%93%E6%9E%9C%E8%83%BD%E6%88%90%E4%B8%BA%E4%B8%8B%E4%B8%80%E6%AC%A1%E5%AE%9E%E9%AA%8C%E7%9A%84%E8%BE%93%E5%85%A5.zh-CN.md
[r20]: ../antigravity-robotics-plugin-research/microduck-training-20261123-25/README.md
[r22]: ../duck-play-pingpang-rearch/README.md
[r25]: ../rise-research/rise-research.zh-CN.md
[r26]: ../self-modeling-rma-research/self-modeling-rma-research.zh-CN.md
