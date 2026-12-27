# 基于力引导学习的无臂双轮足机器人鲁棒跌倒恢复

Haidong Hou, Zhangguo Yu, Tao Han, Hengbo Qi, Khaleel Ghazal, Yu Zhang, Yidong Du, Xuechao Chen, Fei Meng · [原文](https://arxiv.org/abs/2606.14270v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

Haidong Hou、Zhangguo Yu、Tao Han、Hengbo Qi、Khaleel Ghazal、Yu Zhang、Yidong Du、Xuechao Chen、Fei Meng

## 摘要

跌倒后恢复对于腿式机器人的自主运动至关重要。已有方法表明，人形、四足等机器人可以借助手臂或协调多条腿产生支撑力，从多种姿态下恢复。无臂双轮足机器人没有手臂或其他腿提供辅助支撑，只能依靠双腿驱动，恢复尤其困难。为此，我们提出带分阶段奖励的力引导教师–学生框架 FTSR。力引导方法在仿真训练中构造与机器人实时高度直接相关的外部辅助力，明确将该力表述为可优化的约束。通过约束强化学习，引导策略逐步降低对力的依赖、提高机身高度，即便没有手臂支撑也能形成自身的恢复策略。随高度递进的分阶段奖励逐步安排恢复中的稳姿过程及向持续运动的过渡，同时结合教师–学生架构，蒸馏有关力的作用及恢复动力学的特权知识。仿真训练结束后，我们将策略部署在实体无臂双轮足机器人上并做了大量评估。实验确认机器人在多种困难条件下均能鲁棒可靠地恢复，展现出较强的环境适应性和运动鲁棒性，并保留恢复后的完整运动能力。该框架也能有效推广至高自由度人形机器人，验证了实际泛化能力。项目主页为 <a href="https://2350575870.github.io/force-guided.github.io/">项目主页</a>。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

关键词　双轮足机器人、力引导学习、约束策略优化、分阶段奖励。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

稿件于 2026 年 1 月 28 日收到，3 月 24 日修订，5 月 14 日接收。编辑 Lucia Pallottino 评估副编辑与审稿人意见后推荐发表。研究部分受国家自然科学基金 52575004、北京市自然科学基金 L252015 和 L243004 资助。作者单位为北京理工大学机电学院，北京 100081。邮箱 houhaidong@bit.edu.cn，通信作者邮箱 yuzg@bit.edu.cn。数字对象标识符见原页页首。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## I 引言

双轮足机器人兼具腿式运动的地形适应性与轮式移动的效率，引起了研究界的广泛关注 [1][2]。复杂地形上的腿式导航虽已取得重要进展 [3]–[7]，但真实环境中的不确定性仍容易导致机器人跌倒，跌倒后的姿态往往任意且无法预测。早期对腿式机器人跌倒恢复的研究多采用基于模型的策略。适用于多种机器人形态的早期方法依赖执行预先算好的固定轨迹，这些轨迹通常来自运动捕捉或轨迹优化 [8]。这类方法提供了确定性解，但对初始姿态高度敏感，面对实际中多样的倒地构型时，鲁棒性和泛化能力均不足。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<p>为克服这些局限，研究转向基于强化学习（RL）和模仿学习的数据驱动框架。一些方法 [9] 从简化的初始姿态开始训练，以端到端策略学习取代基于模型的优化，大幅提高了恢复成功率和动作鲁棒性。相关研究 [10][11] 进一步处理了从多种姿态、在不同地形上恢复的更具挑战性的场景。迄今，一些研究 [12]–[14] 常用阶段式训练或引入课程学习，把复杂的恢复任务拆成难度逐步增加的阶段，帮助策略稳定习得。</p>

<p>值得注意的是，HoST [15] 为不同类别的奖励设定不同权重，形成复合学习目标，同时通过力课程施加向上的外部辅助再逐渐撤除。这个组合既改善策略质量，也加速收敛。与此同时，模仿学习为生成复杂运动技能提供了互补途径，可以借助专家示范或视频数据，让机器人习得更加自然、近似人类的恢复动作 [16]–[18]。</p>

相比之下，无臂双轮足机器人的恢复面临巨大困难。没有手臂或额外腿的支撑，它们只能靠双腿驱动。未经同行评审的视频 [19] 展示了双轮足机器人从某一特定姿态动态恢复。然而，现有主要依靠奖励的方法应用到无臂双轮足机器人时，往往过早收敛至局部最优。复杂地形中这一问题尤为突出。特殊环境可能让机器人无法调整到特定起始姿态，导致恢复成功率下降，甚至完全失败。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<p>当训练约束过多、收敛条件过于苛刻时，这些方法很容易提前收敛到称为“死点”的局部最优，导致策略训练失败。双轮足机器人有限的关节驱动集中于下肢，缺乏上肢支撑，使问题进一步加剧。过早收敛严重降低了学习效率和真机鲁棒性。</p>

<p>为解决上述问题，我们提出 FTSR。核心的力引导学习在仿真中构造直接随实时高度变化的外部辅助力，并将其明确写成可优化的硬约束 [20]，取代按课程衰减的做法。约束驱动的方法防止策略直接收敛到无用的局部最优，让无臂双轮足机器人实现鲁棒、自适应的跌倒恢复。</p>

<p>为稳定调整姿态并在恢复后继续行驶，我们引入随高度递进的分阶段奖励，依据高度阈值逐步更新目标基座高度。这一关键设计保障训练稳定，分阶段结构 [21] 引导机器人调整姿态，并在站起后继续运动。辅以针对特权力参数改造的教师–学生架构 [22]，FTSR 实现了高效自主恢复，得到真机验证，并显示出迁移到高自由度人形机器人的潜力，见图 1。本文主要贡献如下。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/1R172-337.png"><img src="../assets/facsimile/1R172-337.png" alt="图1 · PDF 第 1 页" width="870" height="539" loading="lazy"></a>

图 1　仿真与实体部署结果。（a）（b）分别展示高自由度宇树机器人与双轮足机器人的仿真恢复。（c）（d）展示后者在不同环境和初始姿态下的真机恢复。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

我们提出的力引导方法把与高度相关的外部辅助力构造成可优化约束，将动作限制在物理可行的恢复轨迹内，使无臂双轮足机器人无需辅助支撑即可鲁棒恢复，并易于扩展到高自由度人形机器人。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

随高度递进的分阶段奖励使训练保持稳定，同时引导机器人调整姿态和执行恢复后的运动。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

首次在真实环境中让无臂双轮足机器人在多种地形上从多种随机姿态恢复，验证了方法的鲁棒性与适应性。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

## II 方法

针对无臂双轮足机器人跌倒恢复中过早收敛到死点的问题，我们提出带分阶段奖励的力引导教师–学生框架（第 II-B 节、算法 1）。课程方法按启发式规则撤除外部辅助，我们则在约束策略优化（CPO，第 II-A 节）中将辅助力和力矩写为可优化的约束，引导策略在发现无臂支撑的恢复方式时逐步减少对辅助力的依赖（第 II-C 节）。同时，高度递进的阶段奖励依据批次高度统计量自动从姿态调整过渡到行驶，保证训练稳定（第 II-D 节）。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### II-A 约束马尔可夫决策过程

约束马尔可夫决策过程（CMDP）[23] 扩展了马尔可夫决策过程，要求在优化长期累计奖励的同时满足资源限制或安全要求等额外约束。本文采用 CMDP，通过可收紧的外力约束，让策略从强引导逐步训练到自主行动。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<p>CMDP 可形式化为元组 ⟨S, A, P, R, γ, C, d⟩。S 为状态空间，A 为动作空间，P 是状态转移概率，R(sₜ,aₜ,sₜ₊₁) 是即时奖励函数，γ 为折扣因子。C = {Cᵢ(sₜ,aₜ,sₜ₊₁)}ᵐᵢ₌₁ 表示执行一个动作产生的 m 项约束成本。每个约束函数 Cᵢ ∶ S × A × S → ℝ 的定义方式与奖励函数相似。d = {d₁,…,dᵢ,…,dₘ} 是各项成本的允许上限。目标是学习最优策略 π* ∶ S → A，在轨迹 τ 上满足所有约束并最大化期望折扣回报。</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/2R381-439.png"><img style="width:min(100%,385px)" src="../assets/facsimile/2R381-439.png" alt="式1 · PDF 第 2 页" width="700" height="163" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

上式中 J<sub>C</sub>ᵢ(π) 表示策略 π 下第 i 项约束的期望回报，定义如下。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/2R478-525.png"><img style="width:min(100%,395px)" src="../assets/facsimile/2R478-525.png" alt="式2 · PDF 第 2 页" width="719" height="114" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

为解决上述优化问题，文献 [20][24] 提出约束策略优化算法，把约束融入信赖域框架，允许采用较大的更新步长。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/2R575-664.png"><img style="width:min(100%,435px)" src="../assets/facsimile/2R575-664.png" alt="式3 · PDF 第 2 页" width="791" height="235" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

Πθ 是以 θ 为参数的策略集合。dπ 表示策略 π 下的状态访问分布，定义为 dπ(s) = (1 − γ) Σₜ₌₀<sup>∞</sup> γᵗ P(sₜ = s | π)。D̄<sub>KL</sub>(π‖πₖ) = E[s∼dπₖ] D<sub>KL</sub>(π‖πₖ)[s] 表示策略之间的期望 KL 散度。δ &gt; 0 为最大步长，A<sup>πₖ</sup>(s,a) 是奖励优势函数，A<sup>πₖ</sup><sub>C</sub>ᵢ(s,a) 为第 i 项约束的优势函数。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### II-B 力引导强化学习框架

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/3W53-194.png"><img src="../assets/facsimile/3W53-194.png" alt="图2 · PDF 第 3 页" width="1772" height="432" loading="lazy"></a>

图 2　力引导跌倒恢复训练框架。在“机器人类型”中选择双轮足或人形机器人。所选机器人经“机器人数据”模块生成教师编码器观测 xᵗₜ 和学生历史观测 oˢₜ:ₜ₋H，分别送入 Eᵗ 和 Eˢ 产生隐变量 zᵗₜ、zˢₜ。“或”模块为教师组选择前者、学生组选择后者，得到 zₜ，与 oₜ、sₜ 拼接后送入共享行动者和评论家网络 π、φ，输出动作 aₜ 与价值估计 V̂ₜ。黄色箭头为训练信号。两种隐变量通过均方误差监督 Eˢ，F、T、Rₜ 和 V̂ₜ 则更新 Eᵗ、π、φ，通过力引导逐渐减少 F、T，使策略向 π* 演化。当超过高度阈值的个体达到总数的三分之二时，随基座升高，Rₜ 从 rᵤ 过渡到 r𝓌，使目标高度和奖励同实际进展同步。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

总体框架见图 2。无臂双轮足机器人恢复时缺乏上肢支撑，纯奖励优化容易使其收敛到死点。因此我们把外部辅助力 F 和力矩 T 作为可优化约束，使策略在发现物理可行的恢复轨迹时逐步减少对外部辅助的依赖。约束引导的探索要求各阶段都能稳定地调整姿态。我们以批次高度统计量取代固定时长，让随高度递进的奖励自动切换。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<p>实现这些机制必须兼顾特权信息和纯本体感知执行。为此采用教师–学生架构。教师编码器 Eᵗ 处理包含接触力、基座高度与全身状态的 xᵗₜ，学生编码器 Eˢ 从历史 oˢₜ:ₜ₋H 学习等效表示。历史由过去 H 步的 oₜ 拼接而成，每个 oₜ ∈ ℝ³⁴ 包含角速度、重力投影、用户指令、关节位置和速度，以及上一动作。“或”模块按个体分组把 zᵗₜ 或 zˢₜ 分派给共享的行动者–评论家网络。得到的 zₜ 分别和当前 oₜ、含高度图与基座高度的 sₜ ∈ ℝ¹⁸⁸ 拼接。网络输出动作 aₜ 和价值 V̂ₜ，参数见表 I，各组件设计见第 II-C、II-D 节。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/3R279-383.png"><img src="../assets/facsimile/3R279-383.png" alt="表1 · PDF 第 3 页" width="794" height="325" loading="lazy"></a>

表 I　网络结构。各列依次为网络、输入、隐藏层与输出，各行分别为行动者、评论家、特权编码器和学生编码器。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### II-C 力引导跌倒恢复训练

力课程按启发式规则撤去辅助，可能使机器人尚未学会稳定站立就倒下，也可能在过强约束下收敛到死点。我们提出力引导学习，在 CPO 中把力与力矩作为可优化的约束，并重新设计其函数形式，使辅助随策略改善而逐步降低。力 F 和力矩 T 的表达式见式（4）。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/3R385-460.png"><img style="width:min(100%,412px)" src="../assets/facsimile/3R385-460.png" alt="式4 · PDF 第 3 页" width="749" height="187" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

式中 μ 为高度系数，决定高度对力和力矩的影响程度。hᶜᵐᵈᵢ 表示质心（CoM）目标高度，h 为当前质心高度。时间系数 t<sub>coeff</sub> = 1 − t/t<sub>tag</sub><sup>step</sup>，其中 t 为当前步，t<sub>tag</sub><sup>step</sup> 为辅助结束步。饱和函数 sat<sub>[0,1]</sub>(·) 将参数限制在 [0,1]。Fmax 和 Tmax 分别为施加在机器人上的最大外力和力矩。Rtag 由目标欧拉角生成，R 由当前欧拉角生成。力轴方向为 n = [0 0 1]ᵀ。log(·) 表示原文所称的 so(3) 上的对数映射，把相对旋转矩阵 Rtag R⁻¹ 映射成瞬时旋转向量 w ∈ ℝ³，即 w = log(Rtag R⁻¹)。其方向与旋转轴一致，二范数等于以弧度表示的转角。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a> · <a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<p>我们的目的还在于训练能适应这些力的策略，让机器人在干预不断减小的条件下学会恢复。受 CPO 启发，我们把力与力矩写成两个约束条件 C₁ = F、J<sub>C</sub>₁(π) ≤ d₁ 和 C₂ = T、J<sub>C</sub>₂(π) ≤ d₂，并将二者纳入训练和式（3）。原始 CPO 需解约束二次规划。我们采用罚函数法，把优化变换为只含 KL 散度约束的简化形式。</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L106-196.png"><img style="width:min(100%,475px)" src="../assets/facsimile/4L106-196.png" alt="式5 · PDF 第 4 页" width="863" height="273" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

A<sup>πₖ</sup>(s,a) 和 A<sup>πₖ</sup><sub>C</sub>ᵢ(s,a) 均由广义优势估计（GAE）计算。用优势函数计算梯度前再做一次标准化，以提高训练稳定性。式（5）用近端策略优化（PPO）求解。为使策略模型能直接获取特权信息，加快收敛并改善稳定性，我们采用教师–学生模型 [25]，目标函数如下。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L319-379.png"><img style="width:min(100%,424px)" src="../assets/facsimile/4L319-379.png" alt="式6 · PDF 第 4 页" width="771" height="190" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

上标 j 表示采用教师模型还是学生模型，j = t 为教师组参数，j = s 为学生组参数。下标 t 表示括号内参数在时刻 t 的值。θ 代表混合网络权重，教师组记为 θ = θ + θₜ，学生组记为 θ = θ。T 为个体与环境交互的轨迹长度，Dʲ 是相应策略生成的数据。rʲₜ 是式（7）定义的重要性采样比，ε 是 PPO 的裁剪范围参数。Āʲₜ 是结合价值函数与约束函数的混合优势函数，定义见式（8）。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L540-684.png"><img style="width:min(100%,432px)" src="../assets/facsimile/4L540-684.png" alt="式7–8 · PDF 第 4 页" width="786" height="471" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

Jʲₜ,Cᵢ(πₖ) 是轨迹中时刻 t 的约束函数值，Aʲₜ,Cᵢ(s,a) 为相应的约束优势函数。与式（5）不同，训练目标是使作用于个体的外力与力矩归零，因此 dᵢ 应尽可能小。为使式（8）中的混合优势函数简化为目标形式 Āʲₜ = Aʲₜ(s,a)，我们在 t = t<sub>tag</sub><sup>step</sup> 时设 dᵢ = 0。评论家使用混合数据集 D = Dᵗ ∪ Dˢ 训练，更新时最小化预测价值 V̂ₜ 与从轨迹回报估得的目标值 Rₜ 的均方误差。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R141-184.png"><img style="width:min(100%,399px)" src="../assets/facsimile/4R141-184.png" alt="式9 · PDF 第 4 页" width="725" height="112" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

学生编码器同样以均方误差（MSE）为训练目标。不同于文献 [25]，我们直接利用个体与环境交互得到的全部轨迹，不把训练限于学生组生成的轨迹。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R248-297.png"><img style="width:min(100%,464px)" src="../assets/facsimile/4R248-297.png" alt="式10 · PDF 第 4 页" width="844" height="112" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/4R298-578.png"><img src="../assets/facsimile/4R298-578.png" alt="算法1 · PDF 第 4 页" width="890" height="900" loading="lazy"></a>

算法 1　FTSR。第 1–4 行，初始化环境和网络，设置罚因子 βᵢ、学习率 αcpo 与 αmse，清空教师、学生回放缓冲区，统一记号。第 5–11 行，每轮按式（4）计算辅助力、力矩和约束成本，用 GAE 及式（8）求优势与混合优势，根据高度阈值更新奖励与阶段。第 12–15 行，按所示梯度更新行动者、评论家及教师编码器。第 16–19 行，逐训练轮次用均方误差更新学生编码器。参数更新式和阶段判断保留原算法排印。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### II-D 随高度递进的分阶段奖励

以往分阶段奖励中的固定目标高度会造成训练不稳定。为此我们根据个体高度阈值逐步更新目标基座高度。最终的奖励函数和权重见表 II。各层采用不同奖励组，依次引导机器人恢复。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a> · <a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<p>（1）上身直立 rᵤ。初始阶段主要用重力投影惩罚，引导机器人把上身从俯卧转为直立，目标基座高度为 hᶜᵐᵈ₁。按高度定义个体集合 S₁ = {i | h &gt; hᶜᵐᵈ₁} 和 S₂ = {i | h &gt; hᶜᵐᵈ₂}。</p>

<p>（2）站起 rₛ。当 |S₁| &gt; 2N/3，即基座高度超过第一目标的个体达到总数 N 的三分之二时，启动该阶段。目标是鼓励机器人收回下身，使腿关节回到接近初始站姿的角度，获得稳定站姿，并把目标基座高度更新为 hᶜᵐᵈ₂。</p>

<p>（3）行走 r𝓌。当 |S₂| &gt; 2N/3，即超过第二目标高度的个体达到总数的三分之二时，进入最终阶段。该阶段促使站起后的机器人正常运动，防止原地不动。目标高度进一步更新到 hᶜᵐᵈ₃。“−”代表该阶段未启用对应奖励。主要奖励函数取自 [25]，为解决几个关键问题，我们另行设计了表 II 中红色标出的奖励项。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/5L54-268.png"><img src="../assets/facsimile/5L54-268.png" alt="表2 · PDF 第 5 页" width="889" height="724" loading="lazy"></a>

表 II　奖励项与权重。依次涉及线速度、角速度、朝向、力矩、关节速度、动作变化率与平滑性、关节位置与能量、基座高度、终止、足距、腿部偏差、避免腾空及轮端力。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

终止惩罚。为防止个体倒地不动，接地超过 10 s 的个体会被终止，按终止数量 nₜₑ 施加惩罚。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

姿态惩罚。为避免不自然的姿态，统计双轮离地的个体数 nₙ𝒻 以惩罚腾空。利用机器人坐标系中左右腿的 Y 坐标惩罚腿间距变化，用左右腿关节角之差 qleft − qright 惩罚不对称姿态。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

用腿奖励。为鼓励站起时使用双腿，当轮端接触力接近总重 M 时给予奖励。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

## III 实验与结果

所有训练均在 NVIDIA GeForce RTX 4070 Super GPU 上借助 Isaac Gym [26] 完成。我们仿真了 4000 个并行环境，其中 3000 个教师个体、1000 个学生个体，共训练 8000 轮。策略以 200 Hz 训练、50 Hz 更新，硬件运行在 500 Hz，以兼顾训练速度和稳定性。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### III-A 训练细节

模型初始化。我们把罚函数法嵌入全局随机搜索框架，通常需要较长的训练。强化学习在长时域任务上的表现常会下降，直接从随机初始化开始可能无法收敛。加深网络可能得到成功率很低的策略，因此我们用 r𝓌 预训练一个基础模型作为初值。机器人学会基本行走时便停止预训练，通常在约 200 轮内。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<p>地形。为改善鲁棒性及仿真到实机的迁移，训练覆盖平地、斜坡（≤20°）、金字塔台阶（阶高 ≤0.12 m）、离散不平地形（起伏 ≤0.12 m）和粗糙表面（粗糙度 ≤0.03 m）。丰富的地形有助于策略跨环境泛化，并减小模型差异带来的迁移偏差。</p>

<p>域随机化。训练时对关键参数进行域随机化（表 III），包括 PD 增益、质心偏移、力矩偏移、关节位置与速度及基座姿态的初始偏差。基座初姿从四种朝向随机选取，原文列为正面、朝下及左右侧卧，并叠加额外姿态扰动。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/5R54-206.png"><img src="../assets/facsimile/5R54-206.png" alt="表3 · PDF 第 5 页" width="810" height="515" loading="lazy"></a>

表 III　域随机化。按参数、采样范围和单位列出基座质量、质心三轴偏移、摩擦、恢复系数、PD 增益、电机强度、初始关节角和基座欧拉角。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### III-B 仿真结果

在相同奖励函数和超参数设置下，我们对以下八种框架进行了比较。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a> · <a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

完整方法（Ours）。将力引导、分阶段奖励结构和教师–学生训练架构结合起来。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

使用力课程（Ours w/ Force Curr.）。以力课程学习策略 [15] 替换力引导，其余组件保持不变。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

去除力引导（Ours w/o Force Guid.）。取消训练中显式的力引导项。机器人仍受外力作用，但不使用力引导方法。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

罚因子 0.02（Ours w/ Force0.02）。基线罚乘子为 0.001。为说明过强的力引导会降低策略性能，对照实验将其增至 0.02。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

去除分阶段奖励（Ours w/o SWR）。舍弃高度递进的分阶段奖励，只保留单层奖励 r𝓌。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

去除教师–学生架构（Ours w/o T-S）。回到标准的行动者–评论家结构。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

使用 RMA 教师（Ours w/ RMA Tea.）。对应文献 [27] 中的教师模型，代表教师–学生学习框架内的最优结果。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

HoST。指文献 [15] 提出的方法。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/6W54-228.png"><img src="../assets/facsimile/6W54-228.png" alt="表4 · PDF 第 6 页" width="1787" height="589" loading="lazy"></a>

表 IV　消融结果（均值 ± 标准差）。平地、斜坡和台阶分别列出成功率、足部移动、平滑性和能耗指标。三组依次消融高度递进的分阶段奖励、力引导和教师–学生架构，箭头表示优选方向。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

我们的框架让无臂双轮足机器人跌倒恢复后仍能持续运动，还能推广到人形平台。消融实验采用 [15] 的指标，在不同地形上评估各组件，结果如下。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a> · <a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<p>随高度递进的分阶段奖励对引导恢复至关重要。若没有初始奖励层和自适应目标高度更新，力引导策略可能在辅助下起身，却会因姿态不良在撤力后倒下。训练时力曲线的明显反弹（图 3、表 IV）反映了收敛缓慢且不稳定。相比之下，分阶段奖励策略能够稳定地以 0.8 m/s 行驶，运动中仍保持较高的恢复成功率（图 4）。</p>

<p>恰当的力引导学习能产生更鲁棒、更高效的恢复策略。传统力课程不能使机器人站起，单用重新设计的力函数虽能起身，但各项指标不理想（表 IV）。我们将力表述为可优化的约束，使策略迅速收敛到低干预且鲁棒的区域。3000 轮后撤去辅助，力快速而稳定地衰减（图 3）。策略训练到 3000 轮时能无外力站立，4000 轮后只需极少调整足部便能稳定下来，在指令速度下仍保持较高成功率（图 4）。</p>

<p>通过教师–学生架构传递的特权信息提高了恢复成功率。仅用本体感知训练的效果有限，引入特权观测则明显改善了表现，与 RMA 教师方案相近（表 IV）。这说明该架构有效蒸馏了力的作用与恢复动力学知识，从而提高恢复过程的总体鲁棒性及适应性。</p>

<p>方法还推广到了 23 自由度的宇树人形机器人，恢复动作稳定、平滑，仅训练 8000 轮就在足部控制和动作平滑性上优于 HoST（图 5），进一步验证了 FTSR。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/5R208-348.png"><img src="../assets/facsimile/5R208-348.png" alt="图3 · PDF 第 5 页" width="875" height="426" loading="lazy"></a>

图 3　外力与高度奖励曲线。曲线越平滑，越快达到极值（最低点或最高点），说明策略越稳定、训练收敛越快。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/6W232-355.png"><img src="../assets/facsimile/6W232-355.png" alt="图4 · PDF 第 6 页" width="1765" height="336" loading="lazy"></a>

图 4　训练中成功率及足部移动距离随迭代次数的变化。相较于无外力基线，力引导方案在 3000 轮时已取得较高恢复成功率，至 4000 轮稳定性进一步提高，说明该方法收敛迅速且有效。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/6R400-608.png"><img src="../assets/facsimile/6R400-608.png" alt="图5 · PDF 第 6 页" width="875" height="680" loading="lazy"></a>

图 5　将力引导方法推广到 23 自由度的宇树人形机器人。（a）从任意姿态站起的习得策略。（b）以关键点三维轨迹展示恢复动作。（c）比较评估验证该策略的平滑性及其相对其他方法的优势。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

### III-C 真机实验

为验证方法的有效性，我们在自行研制的 JiaRan 机器人上部署训练好的策略，测试多种地形和初始姿态。各项实验结果都表明该方法具有鲁棒性和适应性。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<p>我们考察了从正面、背面、侧面和死点姿态恢复至站立的能力，地形包括室内平地、斜坡和台阶（图 6），以及室外草地、斜坡和碎石路（图 7）。策略在这些试验中展现出较强的环境适应性与鲁棒性。表 V 另给出不同户外地形的成功率，共同证实了方法在复杂现实环境中的一致性、稳定性和可靠适应能力。</p>

<p>为展示策略在恢复后仍保留运动能力，我们在草地上踢击机器人并记录完整运动序列（图 8）。可以看到，机器人受较大外力冲击后失衡倒地，随后策略自主驱动它恢复站姿，此后仍保留运动控制能力。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7W53-256.png"><img src="../assets/facsimile/7W53-256.png" alt="图6 · PDF 第 7 页" width="1810" height="674" loading="lazy"></a>

图 6　不同姿态、地形下的站起试验。方框标出死点姿态，即力课程方法最终达到的姿态。我们的方法克服了这一姿态限制，实现完全站起。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7W281-400.png"><img src="../assets/facsimile/7W281-400.png" alt="图7 · PDF 第 7 页" width="1810" height="365" loading="lazy"></a>

图 7　不同初始姿态下的户外站起试验。结果展示了方法的鲁棒性和环境适应性。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/8L221-286.png"><img src="../assets/facsimile/8L221-286.png" alt="表5 · PDF 第 8 页" width="824" height="198" loading="lazy"></a>

表 V　不同户外地形的成功率。草地、斜坡、楼梯各 5/5，合计 15/15。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<p class="credit">译注　正文列举的碎石路与表 V 第三列的楼梯有别。这里保留两处原文，未将楼梯的统计数字移给碎石路。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/8W53-176.png"><img src="../assets/facsimile/8W53-176.png" alt="图8 · PDF 第 8 页" width="1810" height="393" loading="lazy"></a>

图 8　跌倒恢复及后续行驶试验。红箭头表示外部踢击方向，黄色虚线箭头表示基座轨迹。结果说明该方法可以自主恢复并继续执行运动指令。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## IV 结论

本文提出带分阶段奖励的力引导教师–学生框架 FTSR。它使双轮足机器人在随机化的多样地形中从跌倒状态恢复。通过引入力引导，框架解决了不依赖参考轨迹的跌倒恢复问题，保证了稳定性，并提高了训练效率。教师–学生架构结合高度递进的分阶段奖励塑形，通过分阶段训练利用特权信息，得到鲁棒、成功率高的策略。大量仿真和实体双轮足机器人实验验证了方法的鲁棒性、适应性、快速收敛与稳定性，并显示出直接迁移至人形机器人的潜力。后续将检验其在更广泛平台上的适用性。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## 致谢

作者感谢 KinaMind Society 提供技术支持。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## 参考文献

<a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/8L558-752.png"><img src="../assets/facsimile/8L558-752.png" alt="参考文献1–27 · PDF 第 8 页" width="873" height="659" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/8R220-752.png"><img src="../assets/facsimile/8R220-752.png" alt="参考文献1–27 · PDF 第 8 页" width="888" height="1831" loading="lazy"></a>

参考文献1–27<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>
