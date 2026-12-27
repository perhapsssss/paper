# 面向双轮足机器人的 RBF-L1-WBC 方法

Renyi Zhou, Yisheng Guan, Xiaoqun Chen, Haobin Zhu, Qianwen Cao, Guangcai Ma, Tie Zhang, Shouyan Chen · [原文](https://www.mdpi.com/2075-1702/14/2/229) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

Renyi Zhou、Yisheng Guan、Xiaoqun Chen、Haobin Zhu、Qianwen Cao、Guangcai Ma、Tie Zhang、Shouyan Chen

作者单位　1 广东工业大学机电工程学院，广州 510006。2 广州汽车集团股份有限公司先导技术部，广州 510000。3 广州大学机械与电气工程学院，广州 510006。4 华南理工大学机械与汽车工程学院，广州 510640。通讯作者邮箱 maxcsy@gzhu.edu.cn。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## 摘要

双轮足机器人兼有轮式移动的优势和腿足的敏捷性，能在复杂环境中高速运动、越过障碍。然而，其动力学本身不稳定且高度耦合，特别是当任务冲突、外部扰动和建模不确定性同时存在时，鲁棒控制十分困难。本文提出 RBF–L1–WBC 框架。用 L1 自适应控制补偿模型偏差和扰动，用径向基函数（RBF）神经网络逼近线性二次调节器（LQR）增益的非线性变化，再以全身控制（WBC）协调多项任务、缓解控制冲突。实验表明，与经典 LQR、自适应 LQR、经典虚拟模型控制（VMC）等基准控制器相比，该方法在姿态调节精度和速度跟踪精度上均取得具有统计显著性的改善。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

关键词　双轮足机器人、动力学建模、全身控制、L1 自适应控制、线性二次调节器。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

学术编辑　Yugang Liu、Sidney Givigi。2026 年 1 月 13 日收稿，2 月 11 日修订，2 月 14 日录用，2 月 15 日发表。版权 © 2026 归作者所有。获许可方为瑞士巴塞尔 MDPI，文章依知识共享署名许可开放获取。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## 1 引言

轮腿机器人结合了轮式与腿式构型的结构优势，机动性强，越障效率高，通过速度快。其中，双轮腿机器人是本质不稳定的非线性系统，必须主动控制才能保持平衡 [1]。它的动力学有强耦合、时变和多目标控制的特点。目前的研究通常把双轮足机器人近似成倒立摆，采用基于学习的控制 [2]、模型预测控制 [3] 或线性二次调节器（LQR）[原文引用源未找到，5]。Liu [6] 建立简化的二阶倒立摆模型，配合 LQR 控制器，在高度变化时实现动态平衡。Kim [7] 在模型预测控制框架内显式建模轮、腿、臂间的动力学耦合，实现轮腿协调运动，减轻多个执行器输出之间的控制冲突。Xin [8] 把不确定性和扰动评估与虚拟模型控制（VMC）[9] 结合，构成复合控制系统，应对全身动力学耦合和参数时变条件下的运动平衡与抗扰问题。Guo [10] 将模糊比例微分跳跃控制器与 LQR 结合，提高了越障性能和地形适应性。但腿长变化显著改变质心的高度和位置，一阶倒立摆不足以描述轮腿耦合动力学。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a> · <a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a> · <a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<p>全身控制（WBC）[11] 最初为腿式机器人开发，后来用于轮腿平台，处理多任务协调和潜在的控制冲突。典型做法是根据控制目标和动力学约束建立含不等式约束的二次规划，求出可行的反作用力和关节力矩 [12]。借助零空间投影等技术，可以在高优先级任务构成的结构中同时执行低优先级任务，有效处理冗余非线性系统的多目标控制。Klemm [13] 为双轮足机器人 Ascento 开发了分层 WBC 框架，实现实时跳跃规划和轮、腿、质心协调控制。Wang [14] 综合线性输出调节、非线性阻尼分配和无源控制，处理变高度运动中的全身动力学耦合和扰动抑制。Xin [15] 进一步为欠驱动轮腿机器人引入全身动力学控制框架，改善强耦合、动态平衡要求和转向扰动下的协调。后续研究将其扩展为分层力矩控制架构，无需外部感知即可提高对未知不平地面的运动适应能力 [16]。Zhang [17] 在轮腿机器人 Ollie 上用数据驱动的自适应最优输出调节来应对模型偏差和扰动。尽管如此，WBC 通常要求相当精确的动力学模型，处理不确定性的计算代价也很高。</p>

<p>WBC 虽然能有效解决多目标控制冲突，性能却严重依赖动力学模型的精度。一旦有模型偏差或外部扰动等不确定因素，往往需要计算密集的在线优化，大量开销妨碍实时控制。现有基于径向基函数（RBF）[18] 网络的自适应控制方案能够处理不确定性，但大都集中于单一控制目标的参数估计，还没有与 WBC 有效结合来处理模型不确定性。此外，常规 RBF 网络虽能逼近线性扰动，遇到高度非线性、时变的复杂扰动时预测精度有限，难以精确补偿。</p>

<p>针对这些局限，本文提出一种称为 RBF-L1-WBC 的混合控制框架，主要贡献和创新有三方面。第一，我们利用 RBF 网络的非线性逼近能力，分段平滑拟合离线设计的 LQR 控制增益，改变了已有 RBF 自适应控制器直接在线估计参数或补偿扰动的做法。这大幅降低了常规 WBC 实时计算最优增益的在线负担。RBF 网络超参数少、架构轻量，因而更易部署，可以在嵌入式平台上实时控制。第二，我们在 WBC 上层引入 L1 自适应律 [19] 作为快速补偿器，专门实时估计和补偿模型误差、外部扰动。这样将较慢的 WBC 优化与快速 L1 自适应补偿解耦，减轻对模型精度的过度依赖，显著提高系统鲁棒性。最后，通过协同集成 RBF 增益调度、L1 快速自适应及 WBC 多目标优化，框架同时应对计算效率、扰动鲁棒性和任务冲突消解三项关键挑战，整体控制性能明显改善。</p>

## 2 机器人建模与问题界定

### 2.1 机器人模型

图 1 给出本文使用的双轮足机器人模型和坐标系，表 1 列出相应的 Denavit–Hartenberg（DH）[20] 约定参数。图中数字为各坐标系编号。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/3W295-428.png"><img src="../assets/facsimile/3W295-428.png" alt="图1 · PDF 第 3 页" width="687" height="404" loading="lazy"></a>

图 1　双轮足机器人模型。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

根据双轮足机器人的连杆结构，用 D-H 法建立运动学模型。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/3M492-627.png"><img src="../assets/facsimile/3M492-627.png" alt="表1 · PDF 第 3 页" width="1389" height="443" loading="lazy"></a>

表 1　双轮足机器人的 DH 参数。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

这里 i 为连杆坐标系编号，α 为连杆扭角，a 为连杆长度，d 为连杆偏距，θ 为关节角。D 为两轮间距。θ 的下标定义如下。θ<sub>r1</sub>、θ<sub>r2</sub>、θ<sub>r3</sub> 对应右髋、右膝和右轮角，θ<sub>l1</sub>、θ<sub>l2</sub>、θ<sub>l3</sub> 对应左髋、左膝和左轮角。为保持运动学一致，令 θ₃₇ = 0 − (θ<sub>r1</sub> + θ<sub>r2</sub> + θ<sub>r3</sub>)，θ₆₇ = 0 − (θ<sub>l1</sub> + θ<sub>l2</sub> + θ<sub>l3</sub>)。用齐次变换推导躯干与两个轮毂之间的运动学关系。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4M76-133.png"><img style="width:min(100%,595px)" src="../assets/facsimile/4M76-133.png" alt="式1 · PDF 第 4 页" width="1082" height="163" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

这里 c<sub>li</sub> 和 s<sub>li</sub> 分别表示左腿第 i 个关节的 sin(θᵢ) 和 cos(θᵢ)。机器人重心倾角由下式确定。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4M166-198.png"><img style="width:min(100%,451px)" src="../assets/facsimile/4M166-198.png" alt="式2 · PDF 第 4 页" width="820" height="94" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

式中 q = [θ<sub>r1</sub>, θ<sub>r2</sub>, θ<sub>r3</sub>, θ<sub>l1</sub>, θ<sub>l2</sub>, θ<sub>l3</sub>] 是描述当前姿态的关节变量向量，各关节角 θᵢ 由初始角与编码器测量角之差得到。图 1 以左膝为例说明测量约定，θ<sub>l2</sub> 定义为从初始构型转至当前姿态的角位移。由于运动学结构左右对称，右膝、左髋、右髋等其余关节的测量约定与左膝相同，为免图示杂乱重复，未逐一标注。mᵢ 是第 i 个部件的质量，⁰Xᵢ(q) 表示姿态 q 下该部件质心相对坐标系 {0} 的位置，该角度可由式 (1) 求得。轮腿机器人归为轮式倒立摆，其质心倾角见图 2。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/4W398-534.png"><img src="../assets/facsimile/4W398-534.png" alt="图2 · PDF 第 4 页" width="783" height="415" loading="lazy"></a>

图 2　双轮足机器人质心倾角示意图。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

世界坐标系中机器人质心俯仰角 φ<sub>com</sub> 和等效摆长 L 可用下式计算。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4M604-627.png"><img style="width:min(100%,433px)" src="../assets/facsimile/4M604-627.png" alt="式3 · PDF 第 4 页" width="788" height="50" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

上标 7 表示位置向量在机体坐标系 {7} 中表达，原点在两轮中点。下标表示向量投影到 {7} 水平 x–y 平面上的分量。图 2 中 φ<sub>imu</sub> 是惯性测量单元（IMU）[21] 测得的倾角，φ 是基坐标系 {0} 中机器人质心倾角，L 为质心到两轮连线中点的距离。对双轮足机器人变长倒立摆模型作受力分析，得到动力学方程。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5M76-149.png"><img style="width:min(100%,669px)" src="../assets/facsimile/5M76-149.png" alt="式4 · PDF 第 5 页" width="1217" height="218" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

m<sub>w</sub>、M<sub>com</sub> 分别为车轮和等效摆的质量，I<sub>zw</sub> 为车轮绕 z 轴的转动惯量，I<sub>ycom</sub>、I<sub>zcom</sub> 分别为等效摆绕 y、z 轴的转动惯量。式 (5) 中 τ<sub>l3</sub> 和 τ<sub>r3</sub> 分别为左右轮执行器驱动力矩。γ 表示机体偏航角，其二阶导数表示绕竖直轴的角加速度。令状态向量 X = [x, ẋ, φ<sub>com</sub>, φ̇<sub>com</sub>, γ, γ̇]ᵀ，其中 x 为基坐标系 {0} 中机器人沿前进方向的水平位移。输出向量 Y = X，控制向量 U = (τ<sub>l3</sub>, τ<sub>l3</sub>)ᵀ。双轮足机器人的 L(q) 随髋膝关节角而变。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<p class="credit">译注　式 (1) 后的正弦、余弦说明依原版保留。此段所指的左右轮力矩实际见式 (4)，原版 U 的两个下标均印作 l3，使用时应对照该式的和差项。</p>

### 2.2 基于 LQR 的轮腿机器人平衡控制

设计线性反馈控制器 U = −KX，调节双轮足机器人的平衡、行进与转向。将式 (4) 改写为如下状态空间形式。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5M363-385.png"><img style="width:min(100%,435px)" src="../assets/facsimile/5M363-385.png" alt="式5 · PDF 第 5 页" width="790" height="45" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

定义如下二次型性能指标。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5M403-436.png"><img style="width:min(100%,476px)" src="../assets/facsimile/5M403-436.png" alt="式6 · PDF 第 5 页" width="866" height="94" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

Q 为正定矩阵，R 为正定对角矩阵，分别给出状态误差和控制输入的权重。解代数黎卡提方程（ARE）[22] 求辅助矩阵 P，即可计算使性能指标 W 最小的控制增益 K。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5M498-519.png"><img style="width:min(100%,419px)" src="../assets/facsimile/5M498-519.png" alt="式7 · PDF 第 5 页" width="762" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

其中 P 为对称正定矩阵。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### 2.3 基于虚拟模型控制的轮腿机器人腿部控制

在腿末端施加弹簧阻尼虚拟模型，实现机器人高度调节和腿部柔顺性等控制目标，见图 3。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/5W608-779.png"><img src="../assets/facsimile/5W608-779.png" alt="图3 · PDF 第 5 页" width="379" height="553" loading="lazy"></a>

图 3　机器人腿部虚拟弹簧阻尼模型。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

各腿虚拟力定义为<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/6M94-114.png"><img style="width:min(100%,492px)" src="../assets/facsimile/6M94-114.png" alt="式8 · PDF 第 6 页" width="895" height="47" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

其中 i = l, r，k、d 分别为虚拟模型的刚度和阻尼系数。y<sub>id</sub>、yᵢ 分别为实际腿长和期望腿长。期望长度由期望高度 h<sub>d</sub> 和期望姿态 R<sub>d</sub> 导出，即 y<sub>id</sub> = g(h<sub>d</sub>, R<sub>d</sub>)。为满足横滚角控制要求，用 PID 控制器作用于虚拟力，调节横滚角。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/6M189-251.png"><img style="width:min(100%,535px)" src="../assets/facsimile/6M189-251.png" alt="式9 · PDF 第 6 页" width="972" height="195" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

这些式子中 e(t) = r<sub>d</sub>(t) − r(t) 为控制误差，r<sub>d</sub>(t) 表示期望横滚角 θ<sub>roll</sub><sub>d</sub>，y(t) 表示实际横滚角 θ<sub>roll</sub>，u(t) 为施加给机器人腿部的控制输入。左右腿虚拟力 F<sub>yl</sub> 和 F<sub>yr</sub> 可由式 (8) 得到。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<p class="credit">译注　原文先后对 y<sub>id</sub> 的实际值与期望值描述不一致，实际横滚角也混用了 r(t) 和 y(t)。此处保留原文，复现时需先统一约定。</p>

### 2.4 问题描述

俯仰与速度控制　应用 LQR 保持双轮足机器人平衡时，控制增益矩阵 K 由系统矩阵 A 与输入矩阵 B 通过 ARE 确定。髋膝关节角变化影响质心距离 L(q) 和等效摆质量 M<sub>com</sub> 时，需要重新标定反馈增益 K。然而，求解 ARE 的计算和时间成本高，而且建模过程引入误差 ε。因此，反馈增益可表示为<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/6M439-460.png"><img style="width:min(100%,436px)" src="../assets/facsimile/6M439-460.png" alt="式10 · PDF 第 6 页" width="793" height="45" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

横滚角与高度控制　用 VMC 调节双轮足机器人的横滚角。简化科里奥利力项产生建模误差 ε′，腿长 L(q) 的变化又会改变控制模型，因而必须优化 PID 控制器系数 Kp、Ki 和 Kd。最优控制输入 u*(t) 根据当前腿部构型相应的最优增益参数 Kp(L)*、Ki(L)* 和 Kd(L)* 确定。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/6M550-585.png"><img style="width:min(100%,568px)" src="../assets/facsimile/6M550-585.png" alt="式11 · PDF 第 6 页" width="1032" height="96" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

全身协调控制　通过复杂地形时，左右腿的抬升高度与前进速度差异可能引起控制输出不一致或冲突。为此用 RBF 网络逼近各种系统状态下的控制增益 K，用自适应技术减轻不确定性影响，再用 WBC 解决多任务间的控制冲突与耦合，保证运动协调、全身运动稳定。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

## 3 采用 RBF-L1 自适应 LQR 和 RBF-PID-VMC 控制双轮腿机器人

本文提出图 4 所示控制架构，图 5 对所有方法作了综合比较。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7W73-152.png"><img src="../assets/facsimile/7W73-152.png" alt="图4 · PDF 第 7 页" width="847" height="235" loading="lazy"></a>

图 4　RBF 增强的双轮足机器人控制框架。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7W168-386.png"><img src="../assets/facsimile/7W168-386.png" alt="图5 · PDF 第 7 页" width="1363" height="706" loading="lazy"></a>

图 5　各方法综合比较示意图。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### 3.1 基于 RBF-L1 自适应 LQR 的机器人平衡控制

针对反馈增益 K 动态计算的困难，我们用 RBF 神经网络对 K 和质心倾角 φ<sub>com</sub> 分段逼近，并用 L1 自适应控制策略实时补偿。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### 3.1.1 基于 RBF 的 LQR 控制参数整定方法

常规 LQR 控制一般通过求解 ARE 得到反馈增益矩阵 K。随着机器人运动控制系统日趋复杂，特别是地形高低起伏或地貌变化复杂时，机器人质心参数可能发生显著变化。这时 LQR 往往需要频繁重算和调整 K，形成计算瓶颈。另外，前面的等效质心分析表明，确定等效质心参数需要大量矩阵运算，不可避免地增加实时计算负担。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a> · <a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<p>为使反馈增益 K 和等效质心参数都能随机器人状态动态调整，本文采用基于 RBF 神经网络的分段拟合策略。它能自适应调节控制参数，降低计算开销，提高系统响应效率。本文的 RBF 神经网络有输入层、隐层、输出层三层，见图 6。用梯度下降算法更新网络权重。实验设置为学习率 η = 10⁻⁹、动量因子 α = 0.05、三层结构和六个神经元。通过大量预实验与网格搜索优化确定这一组合，以取得控制精度与实时性的最佳折中。极低的学习率（10⁻⁹）保证参数逐渐、稳定更新，有效防止机器人动态控制中发生振荡。动量因子则加速收敛并减小陷入局部最优的风险。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/8W138-268.png"><img src="../assets/facsimile/8W138-268.png" alt="图6 · PDF 第 8 页" width="1003" height="408" loading="lazy"></a>

图 6　RBF 神经网络结构。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

为满足机器人实时控制对计算效率和精度的高要求，我们选择单隐层 RBF 神经网络，主要综合考虑计算复杂度的适应性、函数逼近能力与任务的匹配及实时约束。机器人控制要求在毫秒内完成参数拟合。单隐层 RBF 只涉及核函数激活和线性加权，比多层感知机的计算量小得多。同时，拟合目标是机器人的状态到参数的映射，RBF 的局部激活机制能够高效捕捉其非线性特征。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<p>具体做法是针对不同机器人状态拟合最优反馈增益矩阵 K 和对应的质心参数，使控制增益和质心位置能实时自适应调整，从而改善复杂环境中的响应与控制性能。首先系统遍历机器人各种可能的关节角组合，覆盖工作空间中的典型运动状态。遍历期间，精确计算每组关节配置对应的关键参数，如等效质心倾角、控制反馈增益等，系统存储结果以构建数据集，全面反映不同姿态下与动态控制相关的重要特征参数。</p>

<p>随后用 RBF 神经网络对所建数据集作非线性函数逼近。网络经训练后精确拟合机器人各状态与等效质心倾角、控制反馈增益之间的函数关系。应用此拟合函数，可在实时控制中避免频繁的矩阵运算和 ARE 求解，减轻计算负担，改善控制系统实时性并保证控制精度。为清晰起见，图 7 给出实现流程。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/9W74-338.png"><img src="../assets/facsimile/9W74-338.png" alt="图7 · PDF 第 9 页" width="1156" height="880" loading="lazy"></a>

图 7　融合 RBF 的 LQR 增益与质心调节策略。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### 3.1.2 L1 增强的 LQR 控制器

如第 2.2 节所述，常规 LQR 根据系统动力学方程（即状态空间模型）和二次型性能指标中的权重矩阵 Q、R 设计反馈增益矩阵 K，进而得到控制输出 u。这说明 LQR 的性能从根本上取决于系统模型精度。实践中难以避免模型偏差，如状态空间矩阵 A、B 的误差，也难以避免外部扰动，这些因素会严重损害机器人控制的稳定性。为此，本节将自适应控制原理与 LQR 结合，增强系统抵御模型不确定性和外部扰动的鲁棒性。相应控制框图见图 8。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/9W522-710.png"><img src="../assets/facsimile/9W522-710.png" alt="图8 · PDF 第 9 页" width="1354" height="596" loading="lazy"></a>

图 8　L1 增强的 LQR 控制器框图。<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

定义 A<sub>m</sub> = A − BK，则根据式 (7) 有 Ẋ = A<sub>m</sub> X，Y = CX。设计保证 A<sub>m</sub> 为 Hurwitz 矩阵。现在引入模型不确定项 θ、Ω 和外部扰动项 σ，系统动力学可写为<span class="loc"><a href="../original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M76-109.png"><img style="width:min(100%,503px)" src="../assets/facsimile/10M76-109.png" alt="式12 · PDF 第 10 页" width="914" height="82" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

BΩu<sub>l1</sub>、BθᵀX 和 Bσ 三项分别表示 B 矩阵不确定性、A 矩阵不确定性和外部扰动的影响。如果能准确估计 θ、Ω 和 σ 的真值，就可以把系统看作计及模型偏差和外部扰动的精确模型。为此设计状态预测器。用 θ̂、Ω̂、σ̂ 表示自适应律，即 θ、Ω、σ 的估计，以 X̂ 表示估计的系统输出。为使 X̂、θ̂、Ω̂、σ̂ 收敛到各自的真值 X、θ、Ω、σ，构造下式。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M225-245.png"><img style="width:min(100%,570px)" src="../assets/facsimile/10M225-245.png" alt="式13 · PDF 第 10 页" width="1037" height="50" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

其中 X̃ = X̂ − X。本文给出如下自适应律的数学表达。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M276-361.png"><img style="width:min(100%,538px)" src="../assets/facsimile/10M276-361.png" alt="式14 · PDF 第 10 页" width="978" height="282" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

Proj 表示投影算子。取 Γθ &gt; 0、Γσ &gt; 0、ΓΩ &gt; 0。令 P 为李雅普诺夫方程 A<sub>m</sub> P + PA<sub>m</sub> = −Q<sub>a</sub> 的解，其中 P = Pᵀ &gt; 0，Q<sub>a</sub> = Q<sub>a</sub>ᵀ &gt; 0。根据式 (13) 中的状态预测器，将系统变换到复频域（s 域）。当时间趋于无穷时，s 的极限为 0，有<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M438-458.png"><img style="width:min(100%,477px)" src="../assets/facsimile/10M438-458.png" alt="式15 · PDF 第 10 页" width="867" height="51" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

为保证 Ŷ = r，其中 r 为参考输入，可以推得<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M492-526.png"><img style="width:min(100%,480px)" src="../assets/facsimile/10M492-526.png" alt="式16 · PDF 第 10 页" width="873" height="98" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

其中 r / (CA<sub>m</sub>⁻¹B) 构成前馈项。再设计低通滤波器 L，使输出平滑。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M564-598.png"><img style="width:min(100%,487px)" src="../assets/facsimile/10M564-598.png" alt="式17 · PDF 第 10 页" width="885" height="99" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

定义前馈增益 Kg = −1/(CA<sub>m</sub>⁻¹B)，L = Ω̂KfD/(1 + Ω̂KfD)，D = 1/s，并令 η̂ = Ω̂u<sub>l1</sub> + θ̂ᵀx + σ̂。定义参考指令 r = [φ<sub>comd</sub>, φ̇<sub>comd</sub>]。根据预测模型表达式，L1 增强的 LQR 向系统提供的输入为<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M652-675.png"><img style="width:min(100%,413px)" src="../assets/facsimile/10M652-675.png" alt="式18 · PDF 第 10 页" width="751" height="45" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

### 3.1.3 稳定性分析

为保证系统稳定，设计 H 为李雅普诺夫方程 A<sub>m</sub>ᵀH + HA<sub>m</sub> = −Q<sub>a</sub> 的解，其中 H = Hᵀ &gt; 0，Q<sub>a</sub> = Q<sub>a</sub>ᵀ &gt; 0。由此得到 V̇(X̃, θ̃, Ω̃) ≤ 0，可按如下方式设计自适应律。<span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/10M749-783.png"><img style="width:min(100%,119px)" src="../assets/facsimile/10M749-783.png" alt="式19 · PDF 第 10 页" width="217" height="90" loading="lazy"></a><a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/11M76-149.png"><img style="width:min(100%,427px)" src="../assets/facsimile/11M76-149.png" alt="式19 · PDF 第 11 页" width="776" height="217" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a> · <a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

为在预定范围内约束估计值并使参数平滑适应，更新律引入投影算子 [23]，在自适应过程中施加所需参数限制。<span class="loc"><a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

### 3.1.4 RBF-L1 协同增强的 LQR 控制策略

第 3.1.1 和 3.1.2 节分别用 RBF 神经网络和 L1 自适应控制增强 LQR 控制器，解决了控制参数随机器人状态动态调整，以及模型不确定性和外部扰动的补偿问题。然而在复杂的现实场景中，机器人常常同时面对缓变动力学参数与突发扰动两重挑战。用单一方法很难处理所有不确定性来源。通过离线训练与在线拟合，RBF 神经网络能有效适应系统参数渐变，但对未建模动力学与突发扰动的响应有滞后。<span class="loc"><a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

<p>今后将着重开发在线 RBF 神经网络策略。通过动态调整核函数参数并实现增量学习机制，增强系统对复杂扰动的实时响应能力，弥补当前离线方法的局限。本文尚未针对上述局限作优化，后续研究仍沿用现有方法。</p>

<p>为了应对这些局限并进一步提高系统在复杂环境中的鲁棒性与适应性，本文提出 RBF-L1 协同增强的 LQR 控制策略（RBF-L1-Adaptive-LQR）。核心思想是分层处理不确定性。RBF 神经网络充当前馈优化器，在线辨识并补偿机器人姿态变化引起的缓变动力学参数，为 LQR 提供更准确的基准模型。同时，将 L1 自适应控制器集成为反馈补偿器，专门处理 RBF 网络未能捕获的模型误差及突发外部扰动。两部分协同工作，从不同方面增强 LQR 控制器的性能。</p>

### 3.2 基于 RBF-PID 的机器人腿部虚拟模型控制

常规比例积分微分（PID）控制算法简单且鲁棒，在机器人控制中广泛使用。然而，其性能高度依赖精确的参数整定，难以适应动态变化的环境，常导致控制精度不足、适应性差。为改善复杂地形下的 PID 控制性能，本节在第 2.3 节基础上引入 RBF 神经网络在线整定 PID 参数，实现参数动态优化。利用 RBF 神经网络强大的非线性映射能力与自学习特性，PID 控制器能更好地适应机器人基座横滚角的动态变化，显著改善机器人在复杂地形上的稳定性和适应性。<span class="loc"><a href="../original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a> · <a href="../original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<p>第 3.1.1 节已详述 RBF 神经网络理论基础。根据机器人高度、横滚角和腿部柔顺性的控制要求，在腿末端设置虚拟弹簧阻尼模型，见式 (9) 和图 3。据此建立图 9 所示 RBF-PID 控制算法框图。用 RBF 神经网络逼近轮腿机器人系统输入输出间的雅可比关系 ∂y(t)/∂u(t)。输出相对于输入的雅可比信息表示为</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/12M140-181.png"><img style="width:min(100%,488px)" src="../assets/facsimile/12M140-181.png" alt="式20 · PDF 第 12 页" width="887" height="124" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

系统输出 y(t) 为机器人基座横滚角 θ<sub>roll</sub>，u(t) 表示机器人控制输入。为自适应调节 PID 控制参数，设计参数变化率 Δkp、ΔkI 和 Δkd。用 RBF 神经网络输入输出之间的雅可比信息更新这三个变化率。给定横滚角误差 e = r(t) − y(t)，其中 r(t) = θ<sub>roll</sub><sub>d</sub> 为期望角，把 RBF 神经网络的整定指标设计为 e²/2。用梯度下降法得到 PID 控制器的更新率 Δk<sub>p</sub>、Δk<sub>i</sub>、Δk<sub>d</sub>。更新后的 PID 增益分别为 K<sub>p</sub> = k<sub>p</sub> + Δk<sub>p</sub>、K<sub>i</sub> = k<sub>i</sub> + Δk<sub>i</sub>、K<sub>d</sub> = k<sub>d</sub> + Δk<sub>d</sub>。这里 lr<sub>p</sub>、lr<sub>i</sub>、lr<sub>d</sub> 分别是三个变化率的学习率，k<sub>p</sub>、k<sub>i</sub>、k<sub>d</sub> 为按经验赋予的初值。<span class="loc"><a href="../original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/12W330-588.png"><img src="../assets/facsimile/12W330-588.png" alt="图9 · PDF 第 12 页" width="1494" height="835" loading="lazy"></a>

图 9　基于 RBF-PID-VMC 的机器人腿部控制系统框图。<span class="loc"><a href="../original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

### 3.3 全身控制框架

为协调、优化轮腿机器人的多项控制任务，我们开发基于分层多任务结构的全身控制框架。将全身运动控制问题表述为二次规划（QP）优化 [24]，建立能联合优化轮、腿控制的任务层次。图 10 示意所提出的框架。<span class="loc"><a href="../original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/13W73-254.png"><img src="../assets/facsimile/13W73-254.png" alt="图10 · PDF 第 13 页" width="1289" height="571" loading="lazy"></a>

图 10　RBF-L1-WBC 机器人控制框图。<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

将机器人的状态变量定义为<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/13M295-320.png"><img style="width:min(100%,606px)" src="../assets/facsimile/13M295-320.png" alt="式21 · PDF 第 13 页" width="1101" height="60" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

目标函数写成<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/13M337-370.png"><img style="width:min(100%,474px)" src="../assets/facsimile/13M337-370.png" alt="式22 · PDF 第 13 页" width="861" height="88" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

H 和 f 为状态变量的系数权重。把轮腿机器人的各控制目标转为以下约束方程形式。<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/13M402-423.png"><img style="width:min(100%,460px)" src="../assets/facsimile/13M402-423.png" alt="式23 · PDF 第 13 页" width="837" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

优化框架采用分层结构。第 1 层要求严格满足动力学方程，这是可行性的必要条件。第 2 层把 RBF-L1-LQR 控制器输出的力矩直接映射到车轮，确保核心稳定性。第 3 至第 6 层依次处理高度调节、水平位移控制、横滚角稳定和腿间防干涉协调等次要任务，通过加权最小二乘按重要性安排执行优先级，从而在满足平衡稳定这一首要要求的同时保证动力学可行。具体分层如下。<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<p class="credit">译注　上段为原文所述优先级。下文各小节按约束矩阵编号展开，平衡控制列在第 3.3.6 节。</p>

### 3.3.1 动力学约束层

轮腿机器人的状态变量必须满足全身动力学模型，对应约束方程为<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/13M597-617.png"><img style="width:min(100%,399px)" src="../assets/facsimile/13M597-617.png" alt="式24 · PDF 第 13 页" width="725" height="42" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

其中 A₁ = [M, −I₆ₓ₆]，b₁ = [−Bt]。M 为惯性矩阵，Bt 为简化项，I 为单位矩阵。<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

### 3.3.2 高度控制层

推导机器人高度控制任务在加速度层面的表示。<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/13M690-760.png"><img style="width:min(100%,549px)" src="../assets/facsimile/13M690-760.png" alt="式25 · PDF 第 13 页" width="998" height="235" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

其中 J<sub>h</sub> 为雅可比矩阵，θ̇ = [θ̇<sub>l1</sub>, θ̇<sub>l2</sub>, θ̇<sub>l3</sub>, θ̇<sub>r1</sub>, θ̇<sub>r2</sub>, θ̇<sub>r3</sub>]ᵀ。整理上式得<span class="loc"><a href="../original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M76-99.png"><img style="width:min(100%,399px)" src="../assets/facsimile/14M76-99.png" alt="式26 · PDF 第 14 页" width="725" height="42" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

其中 A₂ = [J<sub>h</sub>, O₁ₓ₆]，b₂ = [Ḧ − J̇<sub>h</sub> θ̇]。设计 PD 控制器，通过控制 Ḧ 调节 H<sub>d</sub> 与 Ḣ<sub>d</sub>。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M132-155.png"><img style="width:min(100%,482px)" src="../assets/facsimile/14M132-155.png" alt="式27 · PDF 第 14 页" width="876" height="50" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

kH 和 dH 分别为 PD 控制器的比例增益与微分增益。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.3 腿末端相对基座的水平位移控制层

腿末端相对基座的水平位移 X 与关节角的关系推导如下。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M229-310.png"><img style="width:min(100%,534px)" src="../assets/facsimile/14M229-310.png" alt="式28 · PDF 第 14 页" width="970" height="259" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

J<sub>X</sub> 为水平位移的雅可比矩阵。可将这些方程整理成<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M344-363.png"><img style="width:min(100%,406px)" src="../assets/facsimile/14M344-363.png" alt="式29 · PDF 第 14 页" width="739" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

其中 A₃ = [J<sub>X</sub>, O₁ₓ₆]，b₃ = [Ẍ − J̇<sub>X</sub> θ̇]。用 PD 控制器调节 Ẍ。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.4 横滚角控制层

将理论横滚角定义为两腿高度差引起机器人基座绕 x 轴的转动 R。于是有<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M439-528.png"><img style="width:min(100%,651px)" src="../assets/facsimile/14M439-528.png" alt="式30 · PDF 第 14 页" width="1184" height="280" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

整理得<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M546-565.png"><img style="width:min(100%,399px)" src="../assets/facsimile/14M546-565.png" alt="式31 · PDF 第 14 页" width="725" height="42" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

其中 A₄ = [J<sub>R</sub>, O₁ₓ₆]，b₄ = [R̈ − J̇<sub>R</sub> θ̇]。用 PD 控制器调节 R̈。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.5 腿部防剪叉控制层

剪叉距离 ΔX 定义为左右腿末端在基座坐标系中沿 x 轴的位置之差。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M643-704.png"><img style="width:min(100%,558px)" src="../assets/facsimile/14M643-704.png" alt="式32 · PDF 第 14 页" width="1015" height="197" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

其中 J<sub>ΔX</sub> 为剪叉距离的雅可比矩阵。可将这些方程整理成<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/14M737-756.png"><img style="width:min(100%,406px)" src="../assets/facsimile/14M737-756.png" alt="式33 · PDF 第 14 页" width="739" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

其中 A₅ = [J<sub>ΔX</sub>, O₁ₓ₆]，b₅ = [ΔẌ − J̇<sub>ΔX</sub> ΔẊ]。用 PD 控制器调节 ΔẌ。<span class="loc"><a href="../original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.6 平衡控制层

将平衡层任务参数定义如下。<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/15M110-144.png"><img style="width:min(100%,480px)" src="../assets/facsimile/15M110-144.png" alt="式34 · PDF 第 15 页" width="872" height="88" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/15M144-179.png"><img style="width:min(100%,478px)" src="../assets/facsimile/15M144-179.png" alt="式35 · PDF 第 15 页" width="869" height="88" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

其中 u<sub>l</sub>、u<sub>r</sub> 代表式 (18) 基于 RBF 和 L1 自适应的 LQR 控制器输出，即<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/15M210-238.png"><img style="width:min(100%,438px)" src="../assets/facsimile/15M210-238.png" alt="式36 · PDF 第 15 页" width="796" height="74" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

这里 K<sub>lqr</sub> 为 LQR 控制器的反馈增益矩阵，X<sub>lqr</sub> = [x, ẋ, φ<sub>com</sub>, φ̇<sub>com</sub>, γ, γ̇]ᵀ 为 LQR 状态向量，u<sub>l1</sub> 为车轮控制器 L1 的输出。综合上述控制目标，得到等式约束参数为<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/15M299-333.png"><img style="width:min(100%,498px)" src="../assets/facsimile/15M299-333.png" alt="式37 · PDF 第 15 页" width="906" height="93" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

不等式约束定义为机器人的执行器约束层，具体如下。<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/15M364-399.png"><img style="width:min(100%,570px)" src="../assets/facsimile/15M364-399.png" alt="式38 · PDF 第 15 页" width="1037" height="93" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

关于控制可行性，该框架采用分层硬约束加软约束策略，保证求解的鲁棒性。具体而言，第 1 层动力学约束作为系统必须满足的硬约束，保证控制指令在物理上可以实现。第 2 至第 6 层任务则通过权重系数转成软约束，本质上是希望满足的优化目标，并非强制要求。这一设计有效避免多任务冲突引起的不可行问题。框架的求解过程等价于式 (22) 的二次规划，决策变量包括各关节的力矩指令。将目标函数最小化求得最优解 x，取其最后六个元素即关节力矩向量 τ，作为最终控制输入。<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

## 4 仿真与实验

为验证所提算法的有效性，我们进行了仿真与实验评估。仿真采用 Gazebo 平台，实验在图 3 所示轮腿机器人上完成。以下各节详述配置和实现设置。<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

### 4.1 仿真部分

### 4.1.1 基于 RBF 神经网络的 LQR 控制器

在 Gazebo 仿真环境（图 11）中，比较机器人高度变化时 RBF-LQR 与常规 LQR 的控制性能。仿真开始时机器人保持稳定平衡，在第 5 s 把高度从 0.26 m 改为 0.20 m。<span class="loc"><a href="../original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/16W73-207.png"><img src="../assets/facsimile/16W73-207.png" alt="图11 · PDF 第 16 页" width="504" height="438" loading="lazy"></a>

图 11　Gazebo 仿真。<span class="loc"><a href="../original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a></span>

图 12 给出了仿真结果。常规 LQR 控制下，稳态俯仰角收敛至约 −1.9°，说明模型偏差使质心在平衡时偏离零俯仰构型。RBF-LQR 控制器则使稳态俯仰角接近 0°。在 t = 5 s 改变质心高度时，经典 LQR 需要约 15 s 恢复平衡，稳态俯仰角由 −1.9° 变为 −2.1°。相比之下，RBF-LQR 在 3 s 内收敛，平衡俯仰角仅由 0° 微变至 −0.1°。这些结果表明常规 LQR 重新计算反馈增益 K 时有明显计算延迟，而 RBF-LQR 能快速适应高度变化。两种方法的平衡俯仰角偏移都源于机器人高度变化改变了整体质心位置。<span class="loc"><a href="../original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/16W402-589.png"><img src="../assets/facsimile/16W402-589.png" alt="图12 · PDF 第 16 页" width="725" height="597" loading="lazy"></a>

图 12　降低高度过程中机器人质心的俯仰响应。<span class="loc"><a href="../original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a></span>

### 4.1.2 基于 L1-LQR 的机器人平衡控制

为验证 L1–LQR 框架的控制性能，设计了四种不同工况，改变载荷、机器人高度、地面摩擦系数和运动速度。图 13a 中通过改变动力学模型的 M<sub>com</sub> 引入载荷扰动。常规 LQR 控制器高度依赖模型精度，出现明显振荡，幅值约 1.5°。相比之下，L1-LQR 在初始瞬态响应后快速收敛，稳态振荡幅值显著减小，约为 0.3°。<span class="loc"><a href="../original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a> · <a href="../original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

<p>图 13b 比较 LQR 和 L1-LQR 对基座高度变化（对应摆长 L）造成的外部扰动的控制效果。实验表明，引入外部扰动之前，即仿真前 10 s，两种算法都能可靠跟踪目标值。在 t = 10 s 时向机器人基座施加 25 N 的扰动力，L1 增强的 LQR 算法优于标准 LQR。其质心最大俯仰角约为 16°，比 LQR 下的最大值（约 20°）低近 4°。图 13c 比较地面摩擦系数变化时的结果。L1-LQR 保持较好的抗扰能力和稳定性，而常规 LQR 对摩擦变化引入的建模不确定性敏感，偏差更大。</p>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/17W221-397.png"><img src="../assets/facsimile/17W221-397.png" alt="图13 · PDF 第 17 页" width="1790" height="541" loading="lazy"></a>

图 13　LQR 与 L1-LQR 性能比较。（a）载荷扰动响应。（b）外力冲击。（c）摩擦变化下的表现。<span class="loc"><a href="../original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

随后改变机器人的运动速度，评估两种算法的控制性能。图 14 表明，在起步和坡道运动阶段，L1-LQR 都将俯仰角波动减小约 1°。结合基座高度、载荷及摩擦变化实验可见，L1 增强的 LQR 比常规 LQR 更鲁棒，尤其更能应对具有模型不确定性和外部扰动的复杂工况。<span class="loc"><a href="../original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/17W541-718.png"><img src="../assets/facsimile/17W541-718.png" alt="图14 · PDF 第 17 页" width="1802" height="542" loading="lazy"></a>

图 14　LQR 与 L1-LQR 的控制比较。坡道速度分别为（a）0.5 m/s、（b）1.0 m/s、（c）1.5 m/s。<span class="loc"><a href="../original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

接着改变机器人速度来评估两种算法的控制性能，结果见图 13。L1-LQR 在起步与过坡时都有效减小了俯仰角波动，降幅约 1°。结合基座高度、质量变化和过坡实验结果，可以得出，在复杂条件下处理模型不确定性和外部扰动时，L1 增强的 LQR 比传统 LQR 鲁棒性更好。<span class="loc"><a href="../original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a> · <a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<p class="credit">译注　原文在图 14 后重复了速度实验的结论并写作图 13。三种坡道速度的曲线实际在图 14。</p>

### 4.1.3 基于 RBF-PID 的轮腿机器人横滚角控制仿真

为评估 RBF-VMC 的有效性，搭建图 15、16 所示单边桥地形仿真。实验比较常规 PID 与 RBF-PID 的横滚角调节性能。仿真期间目标速度依次提高到 0.5、1、1.5 和 2 m/s。图 16 中箭头指示机器人前进方向。<span class="loc"><a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/18W235-299.png"><img src="../assets/facsimile/18W235-299.png" alt="图15 · PDF 第 18 页" width="477" height="155" loading="lazy"></a>

图 15　坡道地形轮廓和参数示意。<span class="loc"><a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/18W315-406.png"><img src="../assets/facsimile/18W315-406.png" alt="图16 · PDF 第 18 页" width="1066" height="270" loading="lazy"></a>

图 16　机器人通过单边坡道示意（仿真）。<span class="loc"><a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

表 2 和图 17 的实验结果显示，RBF-PID 控制方法在不同速度下均改善了横滚角控制性能。最大横滚角显著低于传统 PID，同时未对俯仰角或前进速度造成不利影响。<span class="loc"><a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/18W490-656.png"><img src="../assets/facsimile/18W490-656.png" alt="图17 · PDF 第 18 页" width="656" height="532" loading="lazy"></a>

图 17　机器人以 2.0 m/s 通过单边坡道（快照序列）。<span class="loc"><a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<p class="credit">译注　图 17 原图显示的是响应曲线，上方图注依原文翻译。</p>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/18W681-790.png"><img src="../assets/facsimile/18W681-790.png" alt="表2 · PDF 第 18 页" width="1842" height="359" loading="lazy"></a><a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/19W73-139.png"><img src="../assets/facsimile/19W73-139.png" alt="表2 · PDF 第 19 页" width="1842" height="209" loading="lazy"></a>

表 2　单边坡道上 PID 与 RBF-PID 的控制性能。依次列出期望速度、控制方法、横滚角绝对值最大值、横滚稳态误差、俯仰角绝对值最大值及俯仰稳态误差。<span class="loc"><a href="../original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a> · <a href="../original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

表 2 和图 17 的实验结果表明，RBF-PID 算法在不同速度下的横滚角调节性能更好。具体来说，与经典 PID 控制器相比，它取得了显著更小的最大横滚角，且未牺牲俯仰角稳定性或前进速度。<span class="loc"><a href="../original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

### 4.1.4 基于 RBF-L1-WBC 的轮腿机器人控制仿真

为突出 RBF 神经网络和 WBC 各自的优势，本文比较三种控制策略。第一种称为 L1-VMC，采用分层架构。车轮平衡由 L1 自适应增强的 LQR 负责，补偿模型不确定性与外部扰动。腿部柔顺性由 VMC 管理，结合常规 ID 控制器调节横滚角。核心思想是把轮腿控制解耦成独立模块，简单叠加实现基本功能。<span class="loc"><a href="../original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

<p>第二种 RBF-L1-VMC 在基准上引入 RBF 神经网络在线优化局部控制器。车轮控制结合 RBF-LQR 与 L1 自适应，随质心变化动态调整 LQR 参数。腿部控制则用 RBF-PID 实时整定横滚角控制参数，增强 VMC。尽管 RBF 改善了各模块的适应性，整体架构仍是分层的。</p>

<p>第三种是本文提出的 RBF-L1-WBC，也是核心创新，采用统一优化框架。以全身动力学模型为基础，把平衡、姿态和速度任务表述为带有分层优先级的 QP 问题，进行全局协调，同时协同集成在线估计动力学参数的 RBF 神经网络与处理外部扰动的 L1 自适应控制。</p>

<p>本节设计仿真实验评估全身运动控制策略。在 Gazebo 仿真平台构建单边坡道来模拟复杂地形，采样时间为 2 ms。实验设置与第 4.1.3 节一致，以全面评估全身控制算法在困难地形下的运动表现。接着对前述三种方法的控制效果作比较分析。仿真系统地测试机器人在 0.5 m/s、1 m/s 和 1.5 m/s 三种期望前进速度下的性能。对每种速度，比较机器人通过单边坡道时三种控制策略的运动性能。分析集中在机器人横滚角、质心俯仰角和实际前进速度三项关键响应参数。监测这些指标，定量评估动态、不平地形下各控制方法的稳定性、跟踪精度与总体鲁棒性。为全面衡量控制性能，引入时间加权绝对误差积分（ITAE）[25] 作为指标，数学表达式为</p>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/19M738-780.png"><img style="width:min(100%,445px)" src="../assets/facsimile/19M738-780.png" alt="式39 · PDF 第 19 页" width="809" height="90" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

e(t) 为系统误差，t 为时间。与传统误差度量相比，ITAE 将误差乘以时间，突出后期误差，增加其在总评价中的影响。这意味着 ITAE 既考虑误差大小，又突出系统长期调节能力。此外，不同控制指标量纲和数值范围各异，因此用最小值–最大值归一化方法预处理误差数据。对每种控制方法，汇总横滚角、俯仰角与速度误差的归一化 ITAE，得到综合 ITAE，作为最终评价标准。<span class="loc"><a href="../original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/20M206-227.png"><img style="width:min(100%,530px)" src="../assets/facsimile/20M206-227.png" alt="式40 · PDF 第 20 页" width="964" height="47" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

三种控制方法的仿真结果见图 18 和表 3。<span class="loc"><a href="../original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/20W246-397.png"><img src="../assets/facsimile/20W246-397.png" alt="图18 · PDF 第 20 页" width="1818" height="417" loading="lazy"></a>

图 18　三种控制方法在 1.0 m/s 时的仿真结果。<span class="loc"><a href="../original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/20W422-665.png"><img src="../assets/facsimile/20W422-665.png" alt="表3 · PDF 第 20 页" width="1843" height="827" loading="lazy"></a>

表 3　WBC 与 RBF-L1-LQR-VMC 控制性能仿真。按期望速度分组，每组为超调、稳态误差和 ITAE 值。各方法的行依次为横滚、俯仰、速度及计算开销。注：角度单位为度（°），速度为米每秒（m/s），所有时间相关值用毫秒（ms）表示。<span class="loc"><a href="../original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

根据表 3 单边桥通过仿真结果，所提 RBF-L1-WBC 全身控制策略在横滚角控制精度、动态响应速度和多任务协调性能上明显优于 L1-VMC 与 RBF-L1-VMC，充分验证统一优化框架在多任务协同控制上的优势。具体说，在横滚角变化较明显的低速下，RBF-L1-WBC 将横滚稳态误差限制在 ±0.15° 内，峰值误差比另两种策略分别降低 53.8% 和 14.6%。其综合性能评价指标 ITAE 始终最低，速度跟踪稳态误差保持在 ±0.05 m/s 以内，瞬态响应更平滑。高速场景（1.5 m/s）下，俯仰角稳态误差仅为 ±1.4°，明显优于另两种方法。<span class="loc"><a href="../original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a> · <a href="../original.pdf#page=21" target="_blank" rel="noopener">PDF 第 21 页 ↗</a></span>

<p>考虑到系统的采样周期为 2 ms，计算开销数据清楚地证实，各方法的实时性均有充分保证。比较数据还突出显示了 RBF 神经网络在提高计算效率上的明显优势。RBF-L1-VMC 比传统 L1-VMC 减少逾 70% 的计算开销。在 0.5 m/s 时计算时间从 1.95 ms 大幅减至 0.51 ms，降幅 73.8%。在 1.0 和 1.5 m/s 时分别减少 73.0% 和 71.7%。这说明 RBF 神经网络在保持控制性能的同时，将单周期计算时间压缩到传统方法的约四分之一，计算效率有了质的飞跃。</p>

<p>尽管 RBF-L1-WBC 计算开销略高于 L1-VMC，这恰好说明 RBF 对不同复杂度算法具有普适性。WBC 本身需要求解复杂优化问题，计算负担远高于分层轮腿控制。把 RBF 神经网络与 WBC 结合，既保留 WBC 在多目标协调控制上的优势，又把计算开销控制在合理范围，有效证明 RBF 能减缓复杂算法带来的计算量增长。</p>

<p class="credit">译注　表 3 三档速度下 RBF-L1-WBC 分别为 1.21、1.25、1.28 ms，均低于 L1-VMC 的 1.95、1.96、1.98 ms，高于 RBF-L1-VMC 的 0.51、0.53、0.56 ms。上段“略高于 L1-VMC”与表中数据不符。</p>

### 4.1.5 轮腿机器人实验

双轮足机器人实验平台包括硬件和软件两部分，涉及机器人实体搭建和采用 C# 编程语言的控制开发。图 19 显示控制系统由一台小型工业计算机（PC）和一个以太网转 CAN 转换器组成。工业计算机采用 Beikong 工业控制单元，执行系统有六台电机，分别驱动膝、髋和车轮关节。膝髋关节均采用 HT8115 盘式无刷关节电机。<span class="loc"><a href="../original.pdf#page=21" target="_blank" rel="noopener">PDF 第 21 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/21W542-771.png"><img src="../assets/facsimile/21W542-771.png" alt="图19 · PDF 第 21 页" width="1368" height="732" loading="lazy"></a>

图 19　机器人实验平台的硬件架构。<span class="loc"><a href="../original.pdf#page=21" target="_blank" rel="noopener">PDF 第 21 页 ↗</a></span>

全身运动控制实验按图 15 坡道地形配置搭建单边坡道，采样时间 2 ms。用这一综合实验装置评估全身控制算法下的机器人运动性能。为在现实环境中验证控制策略的有效性，对 L1-VMC、RBF-L1-VMC 和 RBF-L1-WBC 三种方法开展对比测试。实验系统地测试机器人在 0.5 m/s、1.0 m/s 和 1.5 m/s 期望速度下的性能，比较三种控制策略下通过单边坡道时的运动表现。实验结果见图 20 和表 4。<span class="loc"><a href="../original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/22W220-383.png"><img src="../assets/facsimile/22W220-383.png" alt="图20 · PDF 第 22 页" width="1819" height="457" loading="lazy"></a>

图 20　1.0 m/s 时三种控制方法的比较。<span class="loc"><a href="../original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="../assets/facsimile/22W408-643.png"><img src="../assets/facsimile/22W408-643.png" alt="表4 · PDF 第 22 页" width="1843" height="801" loading="lazy"></a>

表 4　WBC 和 RBF-L1-LQR-VMC 的控制性能比较。每档期望速度下列出超调、稳态误差及 ITAE，各方法分横滚、俯仰和速度三行。注：角度单位为度（°），速度为米每秒（m/s），所有时间相关值均以毫秒（ms）表示。<span class="loc"><a href="../original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a></span>

根据表 4 的控制性能比较结果，所提 RBF-L1-WBC 在三项核心性能指标上均显示出全面且显著的优势。在峰值误差控制方面，该策略将 0.5 m/s 时的横滚角误差从 6.03°（L1-VMC）和 3.04°（RBF-L1-VMC）降至 1.95°，分别改善 67.7% 和 35.9%。稳态误差方面，1.5 m/s 时俯仰角稳态误差为 ±0.63°，比 RBF-L1-VMC 的 ±0.81° 优化 22.2%。综合动态性能（ITAE 值）方面，1.0 m/s 时速度 ITAE 为 80.88，比 L1-VMC 的 121.30 低 33.3%。<span class="loc"><a href="../original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a> · <a href="../original.pdf#page=23" target="_blank" rel="noopener">PDF 第 23 页 ↗</a></span>

<p>计算开销方面，尽管 WBC 框架要求全身动力学优化，增加了 RBF-L1-WBC 的复杂度，使计算时间达到 1.25–1.32 ms，高于 RBF-L1-VMC 的 0.53–0.57 ms，但仍明显低于 L1-VMC 的 1.96–1.98 ms，完全满足 2 ms 采样周期内的实时要求。这些结果清楚表明，深度融合 RBF 神经网络的自适应补偿能力与 WBC 统一优化框架，使 RBF-L1-WBC 在控制精度、动态响应与实时性之间取得良好平衡，为动态复杂地形下的轮腿机器人高性能运动控制提供可靠方案。</p>

<p class="credit">译注　上文“速度 ITAE”和 121.30、33.3% 均为作者正文表述。按式 (39)–(40)，表 4 每种方法每档速度的 ITAE 单元格跨横滚、俯仰、速度三行，是综合指标。1.0 m/s 时 L1-VMC、RBF-L1-VMC、RBF-L1-WBC 依次为 126.12、105.50、80.88。该表不能验证正文给出的速度分项和降幅。另在 1.5 m/s 俯仰稳态误差列，±0.81° 属于 L1-VMC，RBF-L1-VMC 为 ±0.94°。表 4 没有计算时间行。</p>

## 5 结论

综合分析实验结果，本文提出的 RBF-L1-WBC 全身控制策略在横滚角控制精度、速度跟踪性能、俯仰角稳定性和多任务协调方面，明显优于 L1-VMC 和 RBF-L1-VMC。具体而言，横滚角控制精度方面，0.5 m/s 下 RBF-L1-WBC 相对另两种方法分别减少 67.7% 和 35.9% 的误差，1.0 m/s 下稳态误差为 ±0.15°，较 L1-VMC 的 ±1.21° 改善 87.6%。速度跟踪方面，1.5 m/s 下稳态误差为 ±0.07 m/s，比 L1-VMC 的 ±0.23 m/s 改善 69.6%。俯仰角稳定性方面，1.5 m/s 下误差峰值为 6.32°，较 RBF-L1-VMC 的 18.53° 降低 65.9%。<span class="loc"><a href="../original.pdf#page=23" target="_blank" rel="noopener">PDF 第 23 页 ↗</a></span>

<p>该策略的根本优势在于统一的多任务分层优化框架。它将机器人全身动力学抽象为二次规划问题，通过设置任务优先级协调平衡、姿态调整和速度跟踪等相互耦合的控制目标，从根本上避免了轮腿控制解耦的模块化方法固有的目标冲突。这一框架的优势反映在综合性能评价指标上。1.5 m/s 时，RBF-L1-WBC 的 ITAE 为 30.06，明显低于 L1-VMC 的 67.94（降低 55.8%）和 RBF-L1-VMC 的 105.50（降低 71.5%）。</p>

<p>同时，RBF 神经网络通过在线实时估计动力学参数和自适应整定控制增益，在系统中发挥关键作用，有效减轻模型不确定性和外部扰动的影响，进一步增强控制器在复杂地形中的适应性与鲁棒性。RBF 的效果体现在 0.5 m/s 时 RBF-L1-VMC 的横滚角误差峰值比 L1-VMC 低 49.6%，而 RBF-L1-WBC 在此基础上进一步优化。</p>

<p>实验结果证实，RBF-L1-WBC 既在横滚角稳态误差、速度跟踪精度及俯仰角误差等关键指标上表现突出，又在三种速度下始终取得最低 ITAE 值（0.5、1.0、1.5 m/s 时依次为 217.59、80.88、30.06），全面优于对比算法。这验证了该策略通过全局优化机制协同改善响应速度与控制精度。计算实时性方面，RBF-L1-WBC 的开销为 1.25–1.32 ms，虽高于 RBF-L1-VMC 的 0.53–0.57 ms，却明显低于 L1-VMC 的 1.96–1.98 ms。该开销完全满足 2 ms 采样周期的实时要求，体现良好的性能与效率平衡。因此，该策略为非结构化环境下轮腿机器人的高性能运动控制提供了有效方案。</p>

<p class="credit">译注　结论将 RBF-L1-VMC 的 105.50 放在 1.5 m/s 下比较。表 4 显示 105.50 对应 1.0 m/s，1.5 m/s 对应 42.70。因此原文的 71.5% 不宜作为同速比较结论引用。</p>

## 作者贡献与声明

作者贡献　构思由 G.M. 和 S.C. 负责，方法由 R.Z. 和 S.C. 负责，调查由 X.C. 负责，形式分析由 X.C. 和 H.Z. 负责，初稿由 H.Z. 撰写，审阅与编辑由 G.M. 和 S.C. 负责，可视化由 Q.C. 负责，监督由 Y.G. 负责，项目管理由 R.Z. 和 T.Z. 负责。所有作者均已阅读并同意发表版本。<span class="loc"><a href="../original.pdf#page=23" target="_blank" rel="noopener">PDF 第 23 页 ↗</a></span>

经费　广州市教育局高校科研项目（编号 80）和国家自然科学基金（编号 62573144）资助本研究。文章处理费由 Renyi Zhou 支付。<span class="loc"><a href="../original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a></span>

数据可用性声明　因隐私问题和／或伦理限制，研究涉及的数据不能公开共享。数据受隐私法规保护，故不提供访问。<span class="loc"><a href="../original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a></span>

利益冲突　作者声明无利益冲突。<span class="loc"><a href="../original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a></span>

## 参考文献

<a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/24W218-798.png"><img src="../assets/facsimile/24W218-798.png" alt="参考文献1–25 · PDF 第 24 页" width="1843" height="1902" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/25W73-265.png"><img src="../assets/facsimile/25W73-265.png" alt="参考文献1–25 · PDF 第 25 页" width="1841" height="624" loading="lazy"></a>

参考文献 [1]–[25]，保留原文著录。<span class="loc"><a href="../original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a> · <a href="../original.pdf#page=25" target="_blank" rel="noopener">PDF 第 25 页 ↗</a></span>

免责声明与出版者说明　所有出版物的陈述、意见和数据仅属各作者与贡献者，不代表 MDPI 或编辑。MDPI 与编辑对内容提及的想法、方法、说明或产品所致人身伤害或财产损失不承担责任。<span class="loc"><a href="../original.pdf#page=25" target="_blank" rel="noopener">PDF 第 25 页 ↗</a></span>
