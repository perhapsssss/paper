# C³-LoRM：基于对比式指令条件低秩调制的轮腿机器人统一多技能运动控制

Xing He, Jiatao Ding, Liang Hu · [原文](https://arxiv.org/abs/2612.11178v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

Xing He、Jiatao Ding、Liang Hu

## 摘要

要用单一策略让轮腿机器人统一执行多种运动技能相当困难，因为轮式滚行、双足步行、跳跃、基座高度调节和地形通过涉及各异的接触模式与互相冲突的目标。我们提出对比式指令条件低秩调制（C³-LoRM）。该架构参数利用率高，把技能特有的行为表示成共享运动骨干网络上的指令条件低秩残差。与混合专家（MoE）策略不同，C³-LoRM 在统一控制器中联合学习共享骨干和由指令调制的低秩子空间。Barlow Twins 正则项使技能指令与其引出的调制参数对齐，减轻干扰，提高技能可分性。仿真实验表明，与 MoE 基线相比，C³-LoRM 以更少的可训练参数取得更好的多技能综合表现和地形通过表现。在 TRON-1 上零样本部署，展示了步态转换、混合地形通过、上楼、跌倒恢复及 20 rad/s 的高速原地旋转。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<p>给工程实践者的说明　对含有不平整地面、楼梯和障碍物的环境，轮腿机器人是有前景的自动巡检与运输平台。这些应用要求机器人在保持平衡的同时掌握多种运动技能，并能在它们之间平顺切换。为每种技能单独开发控制器会增加实现复杂度，使技能转换难以管理。本文通过指令条件低秩调制与对比正则化，把多种运动技能集成到一个策略中。实体轮腿机器人实验展示了轮行、双足步行、跳跃、基座高度调节、不平地形通过、跌倒恢复及高速旋转。控制器无需专门训练模式切换也能在运动模式之间转换。对于机器人自动化系统，这一紧凑框架可以替代多个专用控制器。</p>

作者单位　X. He 与 L. Hu 供职于哈尔滨工业大学（深圳）智能科学与工程学院。J. Ding 供职于北京中关村学院和中关村人工智能研究院。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## I 引言

轮腿机器人把轮子的能效优势与腿的地形适应能力结合起来。这一混合设计支持高速轮行、双足步行、动态跳跃及基座高度调节等多样技能，使机器人能够适应广泛的非结构化环境。传统模型框架 [1]–[5] 可以为特定运动技能提供稳定控制器，却需要精确的动力学模型和手工整定的状态机，很难在复杂地形中实现平顺的多模式转换。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<p>这些技能在接触模式和驱动需求上差异显著。滚行强调轮地持续相互作用，双足步行需要协调间歇接触，跳跃和上下楼梯则要求迅速产生大力并精确稳定机体。尽管如此，它们仍共享维持机体平衡、跟踪速度指令、调节基座姿态和受扰恢复等基本控制能力。如何利用共享结构并保留各技能的适应性，仍是统一轮腿运动的重要难题。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/1R337-578.png"><img src="../assets/facsimile/1R337-578.png" alt="图1 · PDF 第 1 页" width="871" height="843" loading="lazy"></a>

图 1　所提 C³-LoRM 策略在 TRON-1 轮腿机器人上的真机部署。（a）连续调节基座高度。（b）上楼梯。（c）滚行、迈步和跳跃之间的转换。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

深度强化学习（DRL）无需显式建立动力学模型便可学习反馈策略，已成为运动控制的有力工具。不过，用单一策略学习多种轮腿技能会引入多任务干扰。例如，滚行偏好持续接地、平顺跟踪速度，双足步行和跳跃则要求间歇接触、有力的腿部动作和精确的机身稳定。用完全共享的网络联合训练这些行为时，各自的梯度可能相互干扰，导致负迁移和不稳定的切换 [6]–[8]。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a> · <a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<p>为缓解这些问题，有研究利用对抗运动先验（AMP）[9] 或生成式扩散模型 [10]，但往往依赖高质量参考轨迹，或实时推理开销过高，妨碍高频控制部署。无参考方法中的混合专家架构把不同行为分派给不同的专家子网络来减轻干扰。但不同技能仍共享很大一部分稳定与跟踪机制，所以会带来参数冗余 [11][12]。</p>

<p>本文提出端到端的 C³-LoRM，把共享运动骨干网络与受低秩适配（LoRA）[13] 启发的指令条件低秩残差分支结合。共享骨干捕捉平衡与速度调节等基本能力，残差分支建模依赖步态和接触的变化。技能编码器把每条指令映射成紧凑表示，用于调制这些分支。这样既能在低秩子空间中实现技能专门化，又能让各运动模式共用同一策略。</p>

<p>为提高技能指令与相应策略适配的一致性，我们在指令嵌入与对应调制参数之间引入 Barlow Twins 正则项 [14]。它鼓励不同技能引出区分度更高的调制模式，减少表示重叠，提高切换稳定性。主要贡献如下。</p>

将统一的多技能轮腿运动表述为共享稳定策略加上由指令决定的低秩技能适配，利用滚行、双足步行、跳跃、高度调节和地形通过之间共有的平衡结构。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

提出受 LoRA 启发、联合训练的 C³-LoRM 策略架构，用技能指令调制低秩残差分支，无需预训练权重或多个专家子网络，即可使策略随具体技能而改变。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

引入对比学习，在潜空间中区分任务指令，促进技能表示分离，减轻多技能联合训练中的干扰。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

通过大量仿真与真机实验验证，在多地形通过、步态切换、基座高度调节和实机上楼方面，相对于代表性基线取得更好的综合表现。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

## II 相关工作

### II-A 基于学习的腿式与轮腿运动

DRL 已成为机器人运动的有力工具，能为高维且频繁接触的系统学得难以手工设计的反馈策略。借助大规模并行仿真 [15][16]，涵盖地形隐编码 [17][18]、特权教师–学生蒸馏 [19][20] 和仿真到实机动力学建模 [21][22] 的多种框架已在复杂地形上实现鲁棒腿式运动。近来的进展还把学习运动扩展到动态跳跃 [23][24] 和极限感知跑酷 [25]–[27] 等敏捷动作。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<p>与纯腿式机器人相比，轮腿机器人连续滚行与离散迈步的混合动力学提出了额外挑战。现有学习方法因此多聚焦于特定能力。例如，利用多智能体强化学习进行精确轨迹跟踪 [28]，或开发考虑能耗的预测步态选择框架，实现敏捷全向运动 [29][30]。为穿越真实非结构化环境，近期工作提出了盲爬楼梯 [31]、崎岖地形主动调高 [32] 等针对性策略。也有自适应控制策略在外部感知受限时维持部署鲁棒性 [33]。这些方法在各自场景中表现出色，但通常只针对特定步态、地形类型或适配机制。如何将它们集成到统一框架仍缺少充分研究。</p>

### II-B 运动控制的多任务学习

近期研究通过仿生架构 [34]、步态条件奖励塑形 [35]、基于扩散的运动生成 [10][36] 以及专家蒸馏 [8][9][37][38] 探索统一策略学习。MoE 把不同行为路由到专门的子网络，处理多技能干扰 [12][39]–[43]。专门化能提高任务容量，但维护多个专家会增大模型，路由权重变化时还可能引入不连续。因此，高频轮腿控制尤其适合紧凑且受连续条件调节的专门化机制。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a> · <a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<p>低秩适配为网络行为专门化提供了紧凑机制，近期已引入强化学习和运动控制 [44]。我们把这一原理扩展到动态指令条件，通过指令表示连续调制策略的低秩残差分支，无需为每种技能单独存储更新量。</p>

<p>对比表示学习也已用于运动控制中的表示对齐 [45]、地形转换建模 [46]、容错控制 [47] 及隐动力学嵌入 [21][48]。在 C³-LoRM 中，它对技能指令与策略内部相应结构调制的对应关系施加正则，与紧凑的低秩架构互补。多样化技能控制（VSC）[49] 通过对抗模仿未标注的混合参考运动，学得可分的潜在技能。C³-LoRM 把显式任务指令与强化学习产生的低秩调制关联起来，无需参考运动轨迹。</p>

<p>InfoNCE [50] 和 DIAYN [51] 提供了两种相关的表示目标。前者将配对表示与批内负样本对比，后者鼓励不同技能访问可区分的状态。为比较这些机制，我们在相同策略架构和训练设置下实现了基于 InfoNCE、DIAYN 的变体，并与 C³-LoRM 采用的 Barlow Twins 目标比较。</p>

## III 系统概览与问题表述

我们研究为自平衡轮腿机器人的多技能运动学习单一策略。策略需按用户给定的技能指令执行轮行、双足步行、跳跃、基座高度调节和地形通过等异质技能。它们具有共同的平衡要求，但接触模式与驱动优先级不同。因此目标是学得一个以指令为条件的策略，在保留共享稳定结构的同时，使行为适应不同运动模式。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-A 系统框架

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/3W53-326.png"><img src="../assets/facsimile/3W53-326.png" alt="图2 · PDF 第 3 页" width="1799" height="920" loading="lazy"></a>

图 2　C³-LoRM 框架概览。在线策略利用本体观测历史与技能指令，经共享的 C²-LoRM 行动者生成动作。历史编码器提取隐式环境表示，技能编码器生成指令嵌入，调制行动者的低秩残差分支。训练时，非对称评论家使用仿真特权状态更新 PPO。对比分支进一步对齐技能嵌入与指令引出的调制参数，减轻多技能干扰。评论家和对比分支仅在训练时使用，部署时无需保留。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

框架有两个核心部分，一是称为 C²-LoRM 的指令条件低秩策略架构，二是施加在指令引出的调制参数上的对比正则。C²-LoRM 沿用 LoRA 的低秩参数化，但用于端到端训练。具体而言，共享骨干、编码器与低秩因子均从随机初始化开始联合优化。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<p>如图 2，在线策略有两个输入，本体观测历史 oₜ₋H:ₜ 和当前技能指令 cₜ。历史编码器按照混合内部模型（HIM）[21] 将历史映射为紧凑隐表示 z<sub>env</sub>，捕捉近期的机器人与环境交互及隐式动力学。技能编码器同时把 cₜ 映射为技能嵌入 z<sub>skill</sub>，指定轮行、双足迈步、跳跃或调节基座高度等期望模式。</p>

<p>C²-LoRM 行动者用 z<sub>skill</sub> 调制低秩残差分支，主策略骨干则由全部技能共享。给定当前观测和两个隐表示，行动者输出动作 aₜ，包括腿关节目标位置和轮速指令，由底层控制器跟踪。</p>

<p>训练采用非对称行动者–评论家方案。行动者只接收部署时可用的本体观测与技能指令，评论家则额外使用地形和接触等仿真特权状态 sₜ，以更准确地估计价值。通过 PPO，利用各运动任务中采集的奖励 rₜ、动作 aₜ 及价值估计 Vₜ 进行策略优化。行动者由此既能在训练中受益于特权信息，又能学得可部署的反馈策略。部署时移除评论家、调制编码器及对比损失分支，机器人只用历史编码器、技能编码器和 C²-LoRM 行动者执行策略。</p>

### III-B 以指令为条件的强化学习表述

将多技能轮腿运动任务建模为马尔可夫决策过程 M = (S,O,A,C,P,R,γ)。S、O、C 分别表示状态、观测及指令空间，A 为动作空间，P ∶ S × A × C → P(S) 描述随机状态转移，R ∶ S × A × C → ℝ 为奖励函数，γ ∈ [0,1) 是折扣因子。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<p>我们采用非对称行动者–评论家框架。行动者网络仅接收真机可获取的观测和指令，输出动作 aₜ ∼ πθ(aₜ | oₜ₋H:ₜ,cₜ)。训练中，评论家可获取仿真特权状态 sₜ ∈ S，如基座线速度、接触力和局部地形信息。因此评论家定义为 Vφ(sₜ,cₜ)，只用于稳定仿真中的策略优化。</p>

<p>状态空间 S。仅仿真提供的特权状态信息，包括基座线速度、接触力与局部地形高度图。</p>

<p>观测空间 O。本体传感数据的时间历史，包括基座朝向、角速度、关节状态（位置与速度）和先前动作。处理历史序列 oₜ₋H:ₜ，策略可隐式推断环境属性与机器人内部动力学。</p>

<p>动作空间 A。包含 6 个腿关节的目标位置和 2 个驱动轮的速度指令。底层 PD 控制器执行这些动作，以 500 Hz 产生电机力矩。</p>

<p>指令空间 C。共 4 类指令，分别为轮行、双足步行、跳跃和基座高度调节。用 δw、δb、δj、δh ∈ {0,1} 激活相应奖励分支。地形通过不单独设置指令标签，由机器人在不同地形条件下执行运动指令来实现。</p>

<p>奖励函数 R。学习多种运动技能，需要复合奖励来平衡跟踪性能和物理约束。为减少多任务学习中目标冲突造成的梯度干扰，我们实现了奖励路由机制。通过模式指示变量动态启用各技能专属奖励项。总奖励 rtotal 写为</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L588-620.png"><img style="width:min(100%,397px)" src="../assets/facsimile/4L588-620.png" alt="式1 · PDF 第 4 页" width="721" height="95" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

rshare 代表共享的稳定性基准。详细奖励公式见附录 A。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<p>目标函数。我们希望学习最优策略 π*，使轨迹 τ 上的期望折扣回报最大。</p>

<p class="credit">译注　该版本正文提及附录 A，但 arXiv v1 的 12 页 PDF 在文献 [53] 后结束，未附该附录。文中提到的补充材料也不在此 PDF 内。</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L681-715.png"><img style="width:min(100%,349px)" src="../assets/facsimile/4L681-715.png" alt="式2 · PDF 第 4 页" width="634" height="112" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

rₜ 为多目标奖励函数 R 给出的单步奖励。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

终止条件。机器人翻倒、出现不安全的机体接触或达到最大回合长度时，回合结束（dₜ = 1）。翻倒由重力在机体系 z 轴上的投影 gbody,z &gt; 0 判定。非指定连杆（例如基座）与环境碰撞的力超过预定义阈值时，判定为不安全接触。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### III-C 训练目标

用近端策略优化（PPO）[52] 优化策略。以最小化形式写出 PPO 损失。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R204-222.png"><img style="width:min(100%,371px)" src="../assets/facsimile/4R204-222.png" alt="式3 · PDF 第 4 页" width="675" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

Lπ、Lv 和 H(π) 分别表示裁剪代理目标、价值回归误差和熵奖励，c₁、c₂ 分别是价值项和熵项的权重。除 PPO 目标外，C³-LoRM 还对指令引出的调制参数施加对比正则损失。对于每条指令 cₜ，行动者生成一组内部低秩调制参数，拼接为<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R333-355.png"><img style="width:min(100%,377px)" src="../assets/facsimile/4R333-355.png" alt="式4 · PDF 第 4 页" width="685" height="55" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

其中 L 为受调制层数。调制编码器将 mₜ 投影为 z<sub>mod</sub>，在 z<sub>skill</sub> 和 z<sub>mod</sub> 之间施加 Barlow Twins 损失 L<sub>BT</sub>。该正则鼓励技能指令与其引发的策略适配保持一致，减少异质技能之间的表示重叠。总体训练目标为<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R442-463.png"><img style="width:min(100%,338px)" src="../assets/facsimile/4R442-463.png" alt="式5 · PDF 第 4 页" width="614" height="40" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

λ<sub>BT</sub> 控制对比正则强度。值得注意的是，与传统观测层面对比方法不同，L<sub>BT</sub> 直接作用于 C²-LoRM 子空间内部的调制参数 mₜ。由此习得的表示既能实现敏捷运动，又能为每种步态保留专用且解耦的参数空间，有效减轻多任务联合训练中常见的负迁移。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

## IV C³-LoRM 方法

本节介绍所提出的 C³-LoRM。首先介绍为多技能运动提供紧凑策略参数化的 C²-LoRM 模块。随后说明对比调制正则项，它在联合训练中使指令嵌入与对应的策略适配趋于一致。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### IV-A C²-LoRM 架构

为适应不同运动技能间显著的动力学变化，我们把静态 LoRA 架构扩展为动态调制框架。MoE 架构通过在独立子网络之间切换来解耦梯度。C²-LoRM 将技能特有的策略适配限定在低秩潜空间内，利用指令信号动态调制该子空间的仿射变换。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a> · <a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<p>如图 3，对行动者网络中输入为 x ∈ ℝ<sup>din</sup> 的线性变换层，共享分支 W₀ 捕捉与具体技能无关的运动特征，例如平衡调节和速度跟踪。同时，C²-LoRM 引入指令条件低秩残差分支，以潜在技能表示 z<sub>skill</sub> 为外部条件信号。分支包含降维投影矩阵 A ∈ ℝ<sup>(r×din)</sup> 和升维投影矩阵 B ∈ ℝ<sup>(dout×r)</sup>，且 r ≪ min(din,dout)。在低秩子空间内，z<sub>skill</sub> 经过轻量调制层 M，生成特定网络层对应的缩放因子 α ∈ ℝʳ 与平移偏置 β ∈ ℝʳ。低秩动态调制项为</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5L505-526.png"><img style="width:min(100%,387px)" src="../assets/facsimile/5L505-526.png" alt="式6 · PDF 第 5 页" width="703" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

其中 x 为输入，⊙ 表示哈达玛积。将这一动态调制残差与共享骨干特征相加，得到该层最终输出，再经激活函数 σ(·) 产生下一层的输入。网络由此在 z<sub>skill</sub> 调制的、可分性更好的低秩子空间中自适应地重组特征。注意，系统会把所有受控层的调制参数 (α,β) 汇总为统一向量 mₜ。这个向量刻画了特定指令下网络内部的结构适配，只在训练阶段提取，供对比正则使用。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/5L53-216.png"><img src="../assets/facsimile/5L53-216.png" alt="图3 · PDF 第 5 页" width="876" height="529" loading="lazy"></a>

图 3　C²-LoRM 网络架构。模块由共享线性层（左）和并联的低秩动态调制分支（右）组成。用技能表示 z<sub>skill</sub> 生成的参数逐元素调制降维后的输入特征，再把所得低秩残差加到共享骨干特征上，几乎无需增加参数开销即可实现指令条件技能调制。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### IV-B 对比调制正则化

指令调制虽为按技能适配提供了紧凑机制，异质技能的联合训练仍可能使调制模式纠缠。例如滚行、双足步行和跳跃的接触动力学截然不同，相应指令却可能产生相似的低秩适配。这种表示重叠会加剧任务干扰，使运动模式切换不稳。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<p>为此我们引入基于 Barlow Twins 原理 [14]、无需负样本的对比正则目标。如图 4，目的是使指令嵌入 z<sub>skill</sub> 与策略内部产生的调制模式保持一致。具体做法是由调制编码器将向量 mₜ 投影为</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5R385-403.png"><img style="width:min(100%,322px)" src="../assets/facsimile/5R385-403.png" alt="式7 · PDF 第 5 页" width="585" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

z<sub>mod</sub> ∈ ℝ<sup>dz</sup> 与 z<sub>skill</sub> 维数相同。计算批归一化后的 z<sub>skill</sub> 与 z<sub>mod</sub> 之间的交叉相关矩阵 C，约束指令与对应结构适配的一致性。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5R464-499.png"><img style="width:min(100%,351px)" src="../assets/facsimile/5R464-499.png" alt="式8 · PDF 第 5 页" width="639" height="110" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

B 表示批量大小。相应的 Barlow Twins 损失函数写作<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5R526-557.png"><img style="width:min(100%,380px)" src="../assets/facsimile/5R526-557.png" alt="式9 · PDF 第 5 页" width="690" height="88" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

损失函数惩罚不同技能维度之间的冗余相关，使调制表示彼此独立且与潜在技能变量保持一致。通过减少异质技能潜在维度中的冗余，该机制有效优化了各任务在相应子空间内的专门化程度，由此减轻任务干扰，为复杂地形上的平顺模式转换奠定稳定的特征基础。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/5R53-199.png"><img src="../assets/facsimile/5R53-199.png" alt="图4 · PDF 第 5 页" width="888" height="482" loading="lazy"></a>

图 4　基于 Barlow Twins 的对比调制正则。不同多层感知机把 cₜ、mₜ 分别投影为 z<sub>skill</sub> 和 z<sub>mod</sub>。L<sub>BT</sub> 使交叉相关矩阵 C 趋向单位矩阵 I，通过对角项保证语义一致性，借非对角项减少冗余，实现无需负样本的特征解耦。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

## V 实验结果

### V-A 实验设置

我们在逐际动力 TRON-1 轮腿机器人 [53] 上评估 C³-LoRM。平台有两个驱动轮和六个腿关节。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a> · <a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<p>训练设置。所有方法在同一张 RTX 3090 上使用五个随机种子、4096 个并行 Isaac Gym 环境、相同的 PPO 设置，训练 35,000 轮。若最后两个各 1000 轮的窗口之间，奖励、回合长度与地形等级的相对变化均小于 1%，且无持续趋势，就视为实际收敛。各方法都在第 35,000 轮满足条件，故评估 model_35000，报告第 34,001–35,000 轮的平均结果在五个种子间的均值 ± 样本标准差。地形等级为各步态平均课程等级，值越大表示越难。每回合最长 20 s，每 10 s 重新采样指令，回合内模式固定。仿真、策略、底层控制频率分别为 400、100、500 Hz（Kp = 42，Kd = 2.5）。</p>

<p>域随机化。为缩小仿真与真机差距，我们扰动地面摩擦、基座质量、连杆惯量、IMU 朝向（±1.2°）和延迟（0–20 ms）。范围见表 I，更多细节见补充材料。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/6L278-477.png"><img src="../assets/facsimile/6L278-477.png" alt="表1 · PDF 第 6 页" width="718" height="682" loading="lazy"></a>

表 I　域随机化参数。分别给出环境物理、机器人动力学、驱动与控制、传感器及延迟的参数、随机范围和单位。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

基线策略。我们以三个代表性架构与完整 C³-LoRM 比较。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<p>1）带指令的 MLP 基线。把指令加入观测的标准共享多层感知机策略。</p>

<p>2）MoE-Loco。采用四个独立专家的先进 MoE 策略 [41]。</p>

<p>3）本文方法去掉 CL。无对比正则的 C²-LoRM 消融版本。</p>

<p>4）本文方法。包含低秩调制和对比解耦的完整 C³-LoRM 策略。</p>

### V-B 多任务表现

1）仿真实验。首先在仿真中评估策略。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<p>多步态、多地形穿越。基准包括一条 100 m 混合跑道（崎岖斜坡、上下楼梯和离散障碍）以及覆盖多个难度等级的 30 m 单类地形跑道。轮行、双足步行在全部地形上测试，跳跃在崎岖地形上测试。</p>

<p>为了得到统计上稳健的评估，采用五个随机种子（1、2、3、4、5），每项任务汇总 128 个并行环境的指标。大规模评估考虑初始状态和程序生成地形的差异。三项主要指标为：（1）成功率，限时内到达目标距离的比例，混合地形为 99 m，单类地形为 29 m。（2）平均通过时间，成功试验取实际通过时间，失败试验取超时上限。（3）平均行进距离，终止前的前进距离。混合跑道的轮行、双足步行分别限时 200 s、400 s，其余为 60 s。</p>

<p>如表 II，九种设置中 C³-LoRM 在七种上成功率最高。优势在需要大幅改变接触和姿态时最明显。相较 MoE-Loco，楼梯轮行成功率从 39.26% 提至 86.72%，离散地形双足步行从 35.63% 提至 87.50%。通过时间和行进距离总体趋势相同，表明指令调制低秩分支能在不同步态和地形组合下维持有效的技能专门化。</p>

<p>崎岖地形跳跃的成功率为 51.25 ± 4.06%，分别低于 MoE-Loco 和共享 MLP 6.99、5.63 个百分点，但跨种子波动显著较小。与无对比学习变体相比，平均成功率提高 6.13 个百分点。这说明不同训练种子间表现更一致，也表明崎岖地面跳跃仍是局限。平地跳跃达到 100% 成功率（补充材料表 III），提示问题更可能与依赖地形的起跳、着陆有关，而非共享策略无法表示跳跃。</p>

<p>步态切换与基座高度跟踪。图 5–6 和表 III 汇总切换平滑性与指令条件下的基座高度跟踪表现。在恒定前进指令 vₓ = 1.0 m/s 下评估步态切换。背景色区分模式，蓝、黄、绿分别表示轮行、双足步行和跳跃。高度跟踪实验保持同一速度指令并周期性改变基座高度指令。表 III 报告速度或高度均方误差、姿态波动 Φ = std(φ) + std(θ) 及动作变化率均方值 T⁻¹Σₜ‖aₜ − aₜ₋₁‖²。各项指标越小越好。</p>

<p>表 III 中，C³-LoRM 的速度均方误差最低，为 0.0292 ± 0.0050 m²/s²，比 MoE-Loco 降低 78.4%。姿态波动也最低，Φ = (1.1915 ± 0.1510)°，避免了 MLP 与 MoE-Loco 从轮行切换到双足步行时出现的速度下陷和振荡（图 5）。在高度跟踪中（图 6），两个模式都能紧跟指令。去掉 CL 的方案已将双足模式高度均方误差从 MoE-Loco 的 0.0012 ± 0.0005 m² 改善至 0.0005 ± 0.0001 m²，完整方案进一步改善稳定性和动作平滑性。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/7W54-271.png"><img src="../assets/facsimile/7W54-271.png" alt="表2 · PDF 第 7 页" width="1810" height="732" loading="lazy"></a>

表 II　五个训练种子的仿真轨迹结果。（w）、（b）、（j）分别表示轮行、双足步行、跳跃。地形依次涵盖混合、崎岖、楼梯和离散障碍。各组为成功率（%）、平均通过时间（s）和平均行进距离（m）。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7L278-471.png"><img src="../assets/facsimile/7L278-471.png" alt="图5 · PDF 第 7 页" width="852" height="633" loading="lazy"></a>

图 5　vₓ = 1.0 m/s 时，多步态转换期间的速度跟踪和姿态波动比较。底色蓝、黄、绿分别表示轮行、双足步行和跳跃。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7L510-722.png"><img src="../assets/facsimile/7L510-722.png" alt="图6 · PDF 第 7 页" width="852" height="693" loading="lazy"></a>

图 6　vₓ = 1.0 m/s、基座高度指令周期切换时的高度跟踪比较。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/7R280-362.png"><img src="../assets/facsimile/7R280-362.png" alt="表3 · PDF 第 7 页" width="884" height="263" loading="lazy"></a>

表 III　多步态切换与基座高度跟踪仿真指标（均值 ± 标准差）。各列为速度均方误差、稳定性 Φ、平滑性、轮行和双足步行高度均方误差。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

2）真机实验。每种方法选择一个有代表性的训练种子，在 TRON-1 上零样本部署，测试四项任务（图 7–8、表 IV）。混合地形与楼梯任务各试验 5 次，无跌倒、无干预完成即为成功。多步态切换报告代表种子的完成时间。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a> · <a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<p>多步态切换。在 7.2 m 平地跑道上，vₓ = 0.7 m/s，每行进 2.4 m 切换一次指令，顺序为轮行、双足步行、跳跃。代表种子部署中，C³-LoRM 用时 16 s。各基线在双足协调上遇到困难，去掉 CL 的方案、MoE-Loco 和 MLP 分别用时 18、22 和 28 s。</p>

<p>混合地形通过。场地由 36 cm 碎石路和七块踏脚石构成，每个代表种子试验 5 次。轮行模式下 C³-LoRM 与 MoE-Loco 均达 5/5，但 MoE-Loco 较慢且滑移更多。去掉 CL 后因打滑和卡阻仅为 2/5。双足模式下 C³-LoRM 达到 5/5，去掉 CL 为 4/5，MoE-Loco 则 5 次全部失败。</p>

<p>连续上楼。机器人需要连续登上三级 12–15 cm 的台阶。如表 IV，只有 C³-LoRM 能可靠登上全部台阶（5/5）。MLP 基线因足端净空不足跌倒，MoE-Loco 在第一级后失衡。去掉 CL 的消融方案能上第二级，最终却在第三级失败，凸显对比学习对连续登阶时全身协调的重要性。</p>

<p>扩展到差异更大的技能。前述实验评估了轮行、双足步行、跳跃、连续调节基座高度和地形通过五项技能。为考察框架能否容纳其他行为，我们进一步扩展完整 C³-LoRM，加入跌倒恢复或自主翻正和高速旋转，展示的技能总计七项。图 9 给出了实体机器人从两种不同倒地构型恢复的序列和 20 rad/s 的旋转序列。具体动作见补充视频。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/8W52-347.png"><img src="../assets/facsimile/8W52-347.png" alt="图7 · PDF 第 8 页" width="1384" height="1022" loading="lazy"></a>

图 7　在实体 TRON-1 轮腿机器人上部署 C³-LoRM 的连续画面。（a）每 2.4 m 切换步态，依次为轮行、双足步行、跳跃。（b）轮行通过混合地形。（c）双足步行通过混合地形。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/8L365-547.png"><img src="../assets/facsimile/8L365-547.png" alt="图8 · PDF 第 8 页" width="761" height="592" loading="lazy"></a>

图 8　连续登上三级 12–15 cm 台阶。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/8L565-682.png"><img src="../assets/facsimile/8L565-682.png" alt="表4 · PDF 第 8 页" width="880" height="388" loading="lazy"></a>

表 IV　真机切换用时（代表种子）和地形通过成功率（每个代表种子 5 次试验）。依次列出切换任务用时、轮行及双足步行混合地形通过率和登阶成功率。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/9W53-315.png"><img src="../assets/facsimile/9W53-315.png" alt="图9 · PDF 第 9 页" width="1374" height="893" loading="lazy"></a>

图 9　真机展示两项附加技能。（a）（b）从两种倒地构型自主翻正。（c）以 20 rad/s 原地高速旋转。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### V-C 训练表现

图 10 绘出五个种子从第 0 至 35,000 轮的平均奖励和回合长度学习曲线。平均奖励反映多技能目标的优化程度，回合长度衡量自平衡机器人避免跌倒及其他提前终止情形的稳定程度。线与阴影分别为跨种子均值和样本标准差。表 V 报告 35,000 轮检查点的最终统计。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<p>收敛时，C³-LoRM 的奖励（19.03 ± 0.32）和地形等级（4.993 ± 0.105）均最高，回合长度为 1712.3 ± 29.1。移除对比正则使回合长度略增至 1714.8 ± 29.9，但奖励及地形等级都下降。共享 MLP 和 MoE-Loco 收敛时奖励较低、回合较短。这些结果表明，所提调制正则能改善任务表现和地形进阶，同时保持持续运动的稳定性。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/8R372-477.png"><img src="../assets/facsimile/8R372-477.png" alt="表5 · PDF 第 8 页" width="896" height="347" loading="lazy"></a>

表 V　35,000 轮训练中最后 1000 轮的平均指标。报告五个种子的均值 ± 样本标准差，依次为奖励、回合长度和地形等级。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/9L335-570.png"><img src="../assets/facsimile/9L335-570.png" alt="图10 · PDF 第 9 页" width="870" height="772" loading="lazy"></a>

图 10　五个种子在共同训练区间 0–35,000 轮内的训练动态。上下两图分别给出平均奖励与回合长度。曲线为跨种子均值，阴影为样本标准差。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### V-D 模型容量和目标函数消融

表 VI 报告用五个种子扫描模型容量的结果。秩 r = 8 时 C³-LoRM 使用 166 万参数，四专家 MoE 使用 253.7 万，前者少 34.6%。秩从 4 增至 8 有明显改善，增至 16 仅带来小幅额外收益，因此 r = 8 较好地平衡了精度和容量。MoE-Loco 在 E = 4 时平均奖励最高、回合最长。E = 6 虽然地形等级稍高，却需要更多参数，另外两项指标也有所下降。所以比较中采用 E = 4。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<p>我们还用相同的秩 8 行动者对比表示学习目标（表 VII）。InfoNCE 把各指令嵌入与其引出的调制作为正样本对，以小批次内其余样本为负样本。五个种子的结果显示，相比 Barlow Twins，平均奖励较低且波动明显更大，平均回合更短，每轮学习耗时显著增加。</p>

<p>在 DIAYN 式训练中，离散模式充当技能标签，判别器从不含指令的物理状态预测该标签。产生的多样性奖励加到与其他变体相同的任务奖励上。DIAYN 得到更长的回合，但 Barlow Twins 将完整的连续指令与对应调制对齐，获得更高的任务奖励和地形等级。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/9R338-454.png"><img src="../assets/facsimile/9R338-454.png" alt="表6 · PDF 第 9 页" width="890" height="378" loading="lazy"></a>

表 VI　模型容量对训练 35,000 轮后性能的影响（五个种子）。比较不同秩和专家数下的参数量（百万）、奖励、回合长度和地形等级。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/9R456-545.png"><img src="../assets/facsimile/9R456-545.png" alt="表7 · PDF 第 9 页" width="880" height="287" loading="lazy"></a>

表 VII　35,000 轮时不同表示目标的比较（五个种子）。最后一列为每轮耗时，单位为秒。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### V-E 潜空间分析

为评估指令调制特征能否在不同步态之间有效解耦，我们用 t-SNE 可视化习得的隐表示，并以基于距离的指标做定量分析。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

定量指标。将分离比 S 定义为平均类间距离与平均类内距离之比，即 S = d<sub>inter</sub> / d<sub>intra</sub>。d<sub>inter</sub> 衡量不同步态簇中心之间的欧氏距离，越大越好。d<sub>intra</sub> 衡量各簇内部的平均离散程度，越小越好。S 越高，说明潜空间区分不同任务的能力越强，同一任务内又越紧凑。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<p>结果与可视化。表 VIII 中，完整策略分离比达到 2.09 ± 0.13，相比无对比正则的消融方案（1.75 ± 0.14）提高 19.4%。这一增益来自同时增大类间距离（59.33 ± 3.12 对 53.58 ± 3.54）并压缩类内离散程度（28.42 ± 1.00 对 30.70 ± 1.50）。</p>

<p>如图 11 的 t-SNE 可视化，无对比版本已有一定可分性，引入对比正则后分布更紧凑，有效减少异质运动指令间的特征重叠。另外，我们的方法在任意两种步态之间均存在直达路径，而无对比版本在双足步行和跳跃之间切换时需经过中间的轮行步态。这一结构改进既有助于抑制跨任务干扰，又改善了步态切换的平顺性。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/10L53-166.png"><img src="../assets/facsimile/10L53-166.png" alt="图11 · PDF 第 10 页" width="862" height="376" loading="lazy"></a>

图 11　调制潜空间的 t-SNE 可视化。左为本文方法，右为无对比正则的消融方案。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/10L270-356.png"><img src="../assets/facsimile/10L270-356.png" alt="表8 · PDF 第 10 页" width="850" height="287" loading="lazy"></a>

表 VIII　潜空间可分性的定量分析（均值 ± 标准差）。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

### V-F 隐空间插值与未见指令组合

我们进一步考察习得的表示在技能之间的表现。采用五个随机种子各训练 35,000 轮的策略，冻结策略参数，在轮行、双足步行和跳跃三种嵌入之间两两插值。端点嵌入由训练好的技能编码器 E<sub>skill</sub> 生成，无需手动指定。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<p>给定前进速度指令和目标高度，构造两个连续指令值相同、运动模式指示量不同的指令向量 c<sub>A</sub>、c<sub>B</sub>，分别对应端点技能 A、B。嵌入为 z<sub>A</sub> = E<sub>skill</sub>(c<sub>A</sub>)、z<sub>B</sub> = E<sub>skill</sub>(c<sub>B</sub>)。定义插值 z(α) = (1 − α)z<sub>A</sub> + αz<sub>B</sub>，α ∈ {0, 0.25, 0.5, 0.75, 1}。</p>

<p>端点嵌入还依赖连续指令值，若只评估一个速度和高度，结果可能依赖于该工作点。因此我们在共同的 16 × 8 均匀指令网格上重复插值，vₓ ∈ [0.2,1.0] m/s，h ∈ [0.65,0.80] m，侧向速度和偏航角速度指令均为零。在每个网格点，保持连续指令不变，只对技能嵌入插值。长度为 T 步的轨迹上，速度跟踪误差按下式衡量。</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10R298-330.png"><img style="width:min(100%,366px)" src="../assets/facsimile/10R298-330.png" alt="式10 · PDF 第 10 页" width="665" height="96" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

图 12 左列和图 13 左图以“速度均方误差”报告该指标。在相同观测 o 下计算动作路径长度 Lₐ = Σₖ ‖π(o,z(αₖ₊₁)) − π(o,z(αₖ))‖₂，衡量沿每条插值路径的策略输出变化。构成 Lₐ 的相邻动作变化见图 12 右列。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<p>闭环指令评估采用时间上的动作变化 Δa = (1/(T − 1)) Σₜ₌₂ᵀ ‖aₜ − aₜ₋₁‖₂，其中 aₜ 为时刻 t 的策略动作。结果见图 13 右图。Lₐ 在相同观测下沿潜空间插值路径测量动作变化，Δa 则测量连续控制步间的动作变化。所有插值输入仅用于评估，未纳入训练。</p>

<p>图 12 显示，对三条插值路径的内部点取平均后，Barlow Twins 使速度均方误差从 0.0731 ± 0.0561 降至 0.0562 ± 0.0186，相比无对比版本改善 23.2%。均值和跨种子波动均较低，表明在已习得技能之间转换时速度跟踪更一致。</p>

<p>为评估未见指令组合，我们同时启用双足步行和跳跃，训练时排除了这种组合。如图 13，C³-LoRM 将速度均方误差从 0.954 ± 0.765 降至 0.588 ± 0.480，将时间上的动作变化从 1.709 ± 0.524 降至 1.490 ± 0.380。由此可见，对比正则既改善技能间插值，也增强对未见指令组合的鲁棒性。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/11W53-389.png"><img src="../assets/facsimile/11W53-389.png" alt="图12 · PDF 第 11 页" width="1149" height="1149" loading="lazy"></a>

图 12　轮行、双足步行、跳跃嵌入之间两两插值。左列为速度跟踪均方误差。右列为固定观测下相邻插值点之间的动作变化。点与误差棒表示五个训练种子的均值和样本标准差。<span class="loc"><a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/11L415-517.png"><img src="../assets/facsimile/11L415-517.png" alt="图13 · PDF 第 11 页" width="867" height="310" loading="lazy"></a>

图 13　三种已见指令以及未见的双足步行与跳跃同时激活指令下，速度跟踪均方误差及时间上的动作变化。<span class="loc"><a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

## VI 结论

本文提出 C³-LoRM，一种紧凑的自平衡轮腿机器人多技能运动单策略框架。通过联合训练指令条件低秩调制并施加 Barlow Twins 正则，在潜空间区分运动技能。该设计避免了 MoE 策略的参数冗余，又能完成滚行、双足步行、跳跃、基座高度跟踪和不平地形通过。进一步扩展到跌倒恢复与 20 rad/s 高速原地旋转，展示了七项技能。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a> · <a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

<p>五个种子的评估中，C³-LoRM 用比四专家 MoE-Loco 基线更少的参数获得最高综合奖励和较强的多地形表现。潜空间分析还显示，技能分离更清晰，在技能插值和未见指令组合下跟踪有所改善。结合真机实验，这些结果表明，C³-LoRM 为将异质运动技能集成到统一策略中提供了紧凑而有效的框架。</p>

## 参考文献

<a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/11R437-751.png"><img src="../assets/facsimile/11R437-751.png" alt="参考文献1–53 · PDF 第 11 页" width="874" height="1038" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/12L53-751.png"><img src="../assets/facsimile/12L53-751.png" alt="参考文献1–53 · PDF 第 12 页" width="891" height="2413" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/12R53-751.png"><img src="../assets/facsimile/12R53-751.png" alt="参考文献1–53 · PDF 第 12 页" width="888" height="2418" loading="lazy"></a>

参考文献1–53<span class="loc"><a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a> · <a href="../original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>
