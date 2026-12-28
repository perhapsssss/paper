# 双轮足机器人的在线动态运动规划与控制

Songyan Xin, Sethu Vijayakumar · [原文](https://arxiv.org/abs/2003.03678v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

Songyan Xin、Sethu Vijayakumar

## 摘要

在适宜的平坦路面上，轮腿机器人具有轮式机器人的行驶效率，遇到障碍物时，又能像腿式机器人一样灵活地跨过或绕过障碍。本文介绍一种让双轮足机器人实现动态运动的规划与控制框架。我们提出用小车线性倒立摆模型（Cart-LIPM）作为滚动运动的模板，用欠驱动线性倒立摆模型描述步行中的接触变化。随后，逆动力学全身控制器协调包括车轮在内的所有关节，跟踪所生成的运动。整个框架采用分层结构，按模型预测控制（MPC）的方式实现。为了验证这一混合运动生成方法，我们在仿真中设计了两种包含不同类型障碍物的场景。据我们所知，这是首次在双轮足机器人上展示这样的在线动态混合运动。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

关键词　轮式机器人、腿式机器人、双轮足机器人、混合运动、小车线性倒立摆、欠驱动线性倒立摆、最优控制、模型预测控制、分层控制。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

作者单位　英国爱丁堡大学信息学院。电子邮箱为 sxin@ed.ac.uk、sethu.vijayakumar@ed.ac.uk。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## I 引言

在结构化环境中，轮式机器人比腿式机器人运动得更快，效率也更高。不过，面对楼梯、窄沟等复杂地形，腿式机器人的通过能力更强。轮腿机器人有望兼得两者的优势。本文关注双轮足机器人的混合运动，即如图 1 所示同时滚动和步行。这样可以帮助机器人跨过或绕过障碍物。双轮足机器人要实现这种运动并不容易，因为它必须同时维持前向与侧向平衡。对于前向平衡，人们已经在双轮自平衡机器人上进行了大量研究。侧向平衡实质上是一个步行问题，现有的双足机器人研究能提供许多启发。本文把两者统一起来，以实现混合运动。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/1R186-468.png"><img src="../assets/facsimile/1R186-468.png" alt="图1 · PDF 第 1 页" width="776" height="972" loading="lazy"></a>

图 1　进行混合运动的双轮足机器人。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

### I-A 文献回顾

双轮机器人的控制问题主要集中于矢状面内的平衡，即俯仰运动 [1]。最常用的模板是轮式倒立摆模型（WIPM）[2]。要使用线性状态反馈控制 [3]，需要在直立稳定平衡构型附近对这一非线性模型线性化。另一种选择是直接使用非线性方法。文献 [4] 采用微分动态规划（DDP）和 MPC 为轮式人形机器人生成全身运动，但未给出计算时间。我们提出用新的 Cart-LIPM 控制这一方向的运动。与在固定点附近线性化的 WIPM 相比，它在较大的运动范围内仍保持线性。得益于这一性质，MPC 的更新频率可以远高于非线性 MPC。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

线性倒立摆模型（LIPM）已广泛用于生成双足机器人的步行运动 [5][6]。使用它时，足端的驱动形式是一个重要的考虑因素。全驱动 LIPM 假定机器人具有平面足底并可施加踝力矩，因而能在支撑区域内调节零力矩点（ZMP）。相比之下，欠驱动 LIPM 假设为点足，完全无法在足底内调节 ZMP。若将步行运动生成视作足步优化问题，采用的模型不同，问题的表述也不同。对于全驱动 LIPM，已有自动落脚规划方法 [7] 同时优化落脚位置与 ZMP 轨迹。也有针对欠驱动 LIPM 的方法 [8][9]，只优化落脚位置。这些方法引入相似性正则项，惩罚优化足步相对于参考足步的偏离。在先前工作 [10] 中，我们把绝对相似性最小化项换成相对相似性项，免去了预先生成参考足步计划的需要，使足步优化真正自动化。本文沿用这一表述生成侧向迈步运动。<span class="loc"><a href="../original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a> · <a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

文献 [11]–[13] 展示了轮腿系统的运动学规划。这些机器人在行驶中只将腿用作主动悬架。研究者还加入了准静态假设，限制了可实现的运动类型。文献 [14][15] 利用了轮式人形机器人的完整动力学，能够生成关节力矩指令并实现柔顺交互。然而，这类机器人的移动底座很大，难以应对障碍和不平地形。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

近期在轮式四足机器人 ANYmal 上的成果展示了鲁棒的动态混合运动能力。文献 [16]–[18] 提出了不同的轨迹优化（TO）问题表述。它们把车轮纳入控制框架，机器人因此能够同时步行和行驶。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

文献 [4][19][20] 考虑了轮式人形机器人的动态平衡。这些机器人有一个共同的结构特点，即两轮直接连在同一基座连杆上，因而车轮只能用来行驶。相比之下，苏黎世联邦理工学院的 Ascento [21] 和波士顿动力的 Handle [22] 把轮子安装在腿部结构上，使带轮的腿有可能执行步行动作。为越过障碍，研究者实现了跳跃。跳跃虽有效，却未必总是高效，譬如障碍只挡住部分去路时，机器人可以直接迈过去。这要求机器人仅有一条腿着地时也能维持平衡。下面将展示如何通过我们提出的运动合成方法做到这一点。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### I-B 本文贡献

我们提出将 Cart-LIPM 与欠驱动 LIPM 组合，为双轮足机器人生成混合运动。据我们所知，这是首次用 Cart-LIPM 生成滚动运动。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

我们提出具有横滚和俯仰两个自由度的踝关节构型，使滚动与步行能够解耦。这与许多踝部仅有一个俯仰关节的现有轮腿机器人不同，例如轮式 ANYmal [16]、Ascento [21] 和 Handle [22]。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

在全身控制器中，车轮的动力学非完整约束相对轮心定义，因而不再需要像文献 [16] 那样额外参数化车轮朝向。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

## II 控制框架

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/2R77-302.png"><img src="../assets/facsimile/2R77-302.png" alt="图2 · PDF 第 2 页" width="771" height="718" loading="lazy"></a>

图 2　控制框架。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

我们的控制框架接收简单的用户指令，自动生成机器人包括车轮在内的全身运动。图 2 给出了分层结构。输入为质心（CoM）参考速度 v*<sub>c</sub> = [ẋ*<sub>c</sub>, ẏ*<sub>c</sub>, 0]ᵀ 和状态机生成的接触序列。序列包含多个接触状态，包括左支撑（LS）、右支撑（RS）及双支撑（DS）。滚动时只考虑双支撑。步行和混合运动采用相同的接触序列，见图 3。给定期望质心速度及接触序列，运动规划器在笛卡尔空间生成质心与末端执行器的轨迹。全身控制器在考虑一组约束的同时求取最优关节力矩，跟踪这些轨迹。计算出的关节力矩指令送入仿真机器人，系统采集全部传感器读数。状态估计器根据原始数据估计所需的全部机器人状态，反馈给规划器和全身控制器，供下一轮计算使用。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a> · <a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/2R667-707.png"><img src="../assets/facsimile/2R667-707.png" alt="图3 · PDF 第 2 页" width="606" height="86" loading="lazy"></a>

图 3　步行及混合运动的接触序列。Tₛ 为一步的持续时间。<span class="loc"><a href="../original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

为弥合不同层次模型之间的差距，即运动规划器使用简化模型而全身控制器使用完整模型，我们引入 MPC。运动规划器按指定的 MPC 更新频率，结合机器人当前状态重新规划参考轨迹。这使机器人面对外部扰动和内部传感器噪声时更为鲁棒，也更能适应变化。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

## III 运动规划器

本节介绍运动规划器。该模块的输入为质心参考线速度。为简化问题，假设没有转向控制。介绍问题表述之前，我们先从模型谈起。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-A 混合模型

滚动与步行的接触性质不同，因此轮式机器人与腿式机器人通常分开处理。滚动假设与地面连续接触，步行则依赖离散的接触变化。对在地面上滚动且受非完整约束的同一个车轮，这两类接触可以同时出现。在前向滚动方向，接触位置随车轮转动而变。在侧向，接触位置保持不变。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

为简化分析，假设机器人在惯性系中不转向，且轮平面始终平行于惯性系的 x-z 平面。这样可以将矢状面与额状面的运动解耦。如图 4，我们用 Cart-LIPM 生成矢状面内的滚动运动，用欠驱动 LIPM 生成额状面内的步行运动。这两个模型本质上都是标准 LIPM 的变体，组合起来很方便。二者动力学形式相近。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/3R77-208.png"><img src="../assets/facsimile/3R77-208.png" alt="图4 · PDF 第 3 页" width="815" height="429" loading="lazy"></a>

图 4　小车线性倒立摆与欠驱动线性倒立摆。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/3L552-594.png"><img style="width:min(100%,307px)" src="../assets/facsimile/3L552-594.png" alt="式1–2 · PDF 第 3 页" width="559" height="113" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

其中 x<sub>c</sub>、y<sub>c</sub> 表示质心位置，xₚ、yₚ 表示 ZMP 位置，摆的频率 ω = √(g/z<sub>c</sub>)，g 为重力加速度，z<sub>c</sub> 为恒定的质心高度。关键差别在于 ZMP 的性质，xₚ 连续取值，yₚ 离散取值。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-B 矢状面内的滚动运动规划

Cart-LIPM 的动力学式（1）给出了质心与 ZMP 的瞬时关系。质心加速度 ẍ<sub>c</sub> 与二者的距离成正比，因此可以通过控制 ZMP 位置 xₚ 调节质心动力学。根据车轮驱动类型，可以选择 xₚ 的任一高阶导数为控制输入，例如 ẋₚ 或 ẍₚ。这里假定机器人所有关节都采用力矩控制，因而选择 ZMP 加速度 ẍₚ 为控制输入 uₓ，得到以下状态空间模型。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/3R307-393.png"><img style="width:min(100%,406px)" src="../assets/facsimile/3R307-393.png" alt="式3–4 · PDF 第 3 页" width="738" height="269" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

状态 x = [x<sub>c</sub>, ẋ<sub>c</sub>, xₚ, ẋₚ]ᵀ 汇集了质心和 ZMP 的位置与速度。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

由于系统是线性的，可用线性二次调节器（LQR）使之稳定。对这个连续时间系统，将以下二次代价函数最小化，即可求得最优状态反馈控制。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/3R467-529.png"><img style="width:min(100%,345px)" src="../assets/facsimile/3R467-529.png" alt="式5 · PDF 第 3 页" width="627" height="185" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

其中 Q ∈ ℝ⁴ˣ⁴ 与 R ∈ ℝ¹ˣ¹ 分别是状态和输入的权重矩阵。Q 取对角矩阵，各分量根据对应状态的重要性选取。我们最关心参考质心速度的跟踪，故给质心速度状态较大权重。输入权重 R 惩罚控制输入 ẍₚ。车轮加速度与 ZMP 加速度 ẍₚ 有关，所以 R 也间接惩罚车轮驱动。确定 Q、R 后，可由相应的代数 Riccati 方程 [23] 算出最优增益矩阵 K。计入参考速度后的反馈律如下。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/3R675-696.png"><img style="width:min(100%,314px)" src="../assets/facsimile/3R675-696.png" alt="式6 · PDF 第 3 页" width="570" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

x̂ 为状态估计器提供的估计状态，x* 为需要跟踪的参考状态。此处 x* 仅包含参考质心速度 ẋ*<sub>c</sub>。<span class="loc"><a href="../original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

这个最优控制问题通过 LQR 求解，未考虑任何硬约束。有时规划必须加入系统约束，例如运动学极限及摩擦约束。尽管模板模型非常简单，仍能有效施加这些约束。此时可将问题改写为二次规划（QP）。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### III-C 额状面内的步行运动规划

上一节讨论了如何用 Cart-LIPM 生成滚动运动。本节详细介绍侧向步行的实现。由于理想情况下轮与地面是点接触，我们采用欠驱动 LIPM 作为模板。式（2）给出的动力学可以解析求解。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L274-365.png"><img style="width:min(100%,472px)" src="../assets/facsimile/4L274-365.png" alt="式7–8 · PDF 第 4 页" width="859" height="303" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

式（8）给出了 Aᵧ(t) 与 Bᵧ(t) 两个时变矩阵。这也是模型的自然动力学。给定初始状态 y₀ = [y<sub>c</sub>(0), ẏ<sub>c</sub>(0)]ᵀ 和固定的支撑足位置 yₚ 后，质心状态 y(t) = [y<sub>c</sub>(t), ẏ<sub>c</sub>(t)]ᵀ 就是时间的函数。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

由于模型欠驱动，步行规划变成落脚位置优化问题。一旦确定未来的足步，质心运动也随之确定。具体而言，给定当前质心状态估计 ŷ₀ 和支撑足位置估计 ŷₚ,₀，触地时刻的质心状态为<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L487-505.png"><img style="width:min(100%,355px)" src="../assets/facsimile/4L487-505.png" alt="式9 · PDF 第 4 页" width="645" height="45" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

T₀ 表示当前步的剩余时间。由于 ŷₚ,₀ 固定，无法改变 y₁。若没有双支撑，机器人会瞬间切换支撑，当前步的终态便成为下一步的初态。再走一步后，质心状态变为<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L569-588.png"><img style="width:min(100%,354px)" src="../assets/facsimile/4L569-588.png" alt="式10 · PDF 第 4 页" width="644" height="45" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

Tₛ 为固定的步时，状态 y₂ 只取决于落脚位置 yₚ,₁。重复这一过程可得<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4L616-664.png"><img style="width:min(100%,372px)" src="../assets/facsimile/4L616-664.png" alt="式11 · PDF 第 4 页" width="677" height="146" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

N 是待优化步数。可见，所有未来质心状态都是未来足步的函数。要优化这些状态，可把未来所有落脚位置组成优化变量 yₚ = [yₚ,₁, yₚ,₂, …, yₚ,<sub>N</sub>]ᵀ。我们的首要目标是跟踪参考质心速度 v*ᵧ。另一项重要任务是用先前提出的相对距离相似性正则项 [10] 使双脚保持间距，避免自碰撞。总代价定义如下。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R122-158.png"><img style="width:min(100%,444px)" src="../assets/facsimile/4R122-158.png" alt="式12 · PDF 第 4 页" width="808" height="108" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

其中 Δyₚ,ᵢ = yₚ,ᵢ − yₚ,ᵢ₋₁ 是相邻两步之间的步长。期望步长定义为 Δy*ₚ,ᵢ = s·(−1)ⁱd，d 为期望足间净距，s 表示当前支撑相，左支撑取 1，右支撑取 −1。步长相似性代价项只是鼓励两脚分开。在极端情形下，例如受到很强的侧向扰动时，需要施加步长硬约束 dₘᵢₙ ＜ s·(−1)ⁱΔpᵧ,ᵢ ＜ dₘₐₓ（i = 1,…,N），防止双脚相撞或腿过度伸展。值得一提的是，MPC 实现中只有第一个最优落脚位置 y*ₚ,₁ 用于调整摆动足轨迹。质心轨迹可由式（7）计算。更新后的质心轨迹和摆动足轨迹送至全身控制器跟踪。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

## IV 全身控制器

全身控制器在满足指定约束的同时跟踪规划器给出的轨迹。混合运动中需要跟踪的目标包括质心、支撑轮轮心和摆动轮轮心的位置。车轮必须与其余关节协调才能完成任务，因此需要考虑多刚体系统的完整动力学。运动方程为<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/4R447-466.png"><img style="width:min(100%,387px)" src="../assets/facsimile/4R447-466.png" alt="式13 · PDF 第 4 页" width="703" height="50" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

M(q) ∈ ℝ⁽ⁿ⁺⁶⁾ˣ⁽ⁿ⁺⁶⁾、h(q,q̇) ∈ ℝⁿ⁺⁶ 分别为质量矩阵和非线性项。系统构型 q ∈ SE(3) × ℝⁿ 包括基座连杆的位姿和 n 个驱动关节的位置。q̇、q̈ ∈ ℝⁿ⁺⁶ 分别为广义速度与广义加速度。选择矩阵 S = [0ₙₓ₆ Iₙₓₙ] 选出驱动关节，τ ∈ ℝⁿ 为驱动关节力矩。J<sub>C</sub> ∈ ℝ<sup>(3n<sub>c</sub>×(n+6))</sup> 是拼接的接触雅可比矩阵，即 J<sub>C</sub> = [J₁ᵀ J₂ᵀ … J<sub>nc</sub>ᵀ]ᵀ，n<sub>c</sub> 为接触数。λ ∈ ℝ<sup>(3n<sub>c</sub>)</sup> 是与接触雅可比矩阵对应的拼接接触力向量。<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### IV-A 优化问题的表述

优化的目标是跟踪一组任务。当解空间不足以同时实现全部任务时，需要一种机制化解冲突。可以采用加权方法或者严格分层方法。实际上二者可以统一起来，在不同层之间施加严格优先级，在同层任务之间允许软性折中。具体来说，全身控制问题写成一系列按严格优先顺序求解的级联二次规划 [24]。优化变量为 ξ = [q̈ᵀ λᵀ]ᵀ。优先级为 p 的任务定义为<span class="loc"><a href="../original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a> · <a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5L107-135.png"><img style="width:min(100%,370px)" src="../assets/facsimile/5L107-135.png" alt="式14 · PDF 第 5 页" width="673" height="88" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

Aₚ 和 bₚ 定义等式约束，Cₚ 和 dₚ 定义不等式约束。它们由优先级同为 p 的全部任务拼接而成。W<sub>eq</sub>,p 与 W<sub>ineq</sub>,p 是为该层任务赋权的对角矩阵。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### IV-B 任务

上一节给出了通用优化表述（14）。本节着重讨论对混合运动有重要意义的任务。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

1）动力学约束与力矩限制。系统动力学方程（13）可改写为两部分 [25]。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5L277-317.png"><img style="width:min(100%,336px)" src="../assets/facsimile/5L277-317.png" alt="式15a–15b · PDF 第 5 页" width="610" height="104" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

上面六行对应浮动基座，用作系统动力学约束。下面的驱动部分可根据关节加速度和接触力求得关节力矩 τ = Mτ q̈ + hτ − Jᵀ<sub>C</sub>,τ λ。利用这一关系还可定义力矩限幅约束 τ ∈ [τ⁻, τ⁺]。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

2）摩擦与单边约束。用摩擦棱锥近似摩擦圆锥，并对接触力 λ 施加约束。在各接触力 fᵢ 的局部坐标系下，约束可写为 |fᵢ,ₓ| ≤ μfᵢ,𝓏、|fᵢ,ᵧ| ≤ μfᵢ,𝓏，其中 μ 是摩擦系数。单边约束要求接触力的 z 分量为正，即 fᵢ,𝓏 &gt; 0。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

3）非完整约束。非完整约束保证接地轮纯滚动，即沿轮径向不打滑、沿轮轴向不侧滑。图 5 展示了我们的双自由度踝关节。横滚和俯仰关节均主动控制。横滚关节仅在有限范围内运动，俯仰关节则可不受限地连续旋转。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/5R81-282.png"><img src="../assets/facsimile/5R81-282.png" alt="图5 · PDF 第 5 页" width="666" height="689" loading="lazy"></a>

图 5　双自由度踝关节由横滚和俯仰关节构成。I 是惯性坐标系原点。W 表示轮心，同时也是车轮连杆坐标系的原点。C 为轮地接触点。轮子的前进方向 ĥ<sub>W</sub> 由轮转轴与地面法向定义，ĥ<sub>W</sub> = ŷ<sub>W</sub> × ẑ<sub>I</sub>。r 为轮半径。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

我们相对于轮心 W 推导非完整约束，而不在接触点 C 上建立约束。在惯性系 I 中，C 点速度与 W 点速度有如下关系。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5L588-609.png"><img style="width:min(100%,333px)" src="../assets/facsimile/5L588-609.png" alt="式16 · PDF 第 5 页" width="605" height="37" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

v<sub>W</sub> = J<sub>W</sub> q̇ 是轮心线速度。由于 W 位于转轴上，车轮自转不影响它。ω<sub>W</sub> 为车轮角速度，可写成 ω<sub>W</sub> = ω̂<sub>W</sub>·‖ω̂<sub>W</sub>‖ = ŷ<sub>W</sub>·q̇<sub>W</sub>，其中 q̇<sub>W</sub> 指车轮关节速度。r<sub>WC</sub> 为由 W 指向 C 的向量。运动学非完整约束要求 C 相对地面的速度为零，即 v<sub>C</sub> = 0。结合式（16）得到<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5L718-738.png"><img style="width:min(100%,326px)" src="../assets/facsimile/5L718-738.png" alt="式17 · PDF 第 5 页" width="593" height="37" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

对时间求导，得到加速度层面的非完整约束。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5R416-440.png"><img style="width:min(100%,432px)" src="../assets/facsimile/5R416-440.png" alt="式18 · PDF 第 5 页" width="786" height="43" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

v̇<sub>W</sub> = J<sub>W</sub> q̈ + J̇<sub>W</sub> q̇ 为 W 的线加速度。ω̇<sub>W</sub> 为车轮角加速度，与车轮关节加速度 q̈<sub>W</sub> 的关系为 ω̇<sub>W</sub> = ŷ<sub>W</sub>·q̈<sub>W</sub>。把这些关系代入式（18）可得<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5R495-523.png"><img style="width:min(100%,458px)" src="../assets/facsimile/5R495-523.png" alt="式19 · PDF 第 5 页" width="832" height="49" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

[ ]× 表示斜对称叉乘算子。定义车轮选择矩阵 S<sub>W</sub>，选出车轮关节的速度和加速度，即 q̇<sub>W</sub> = S<sub>W</sub> q̇，q̈<sub>W</sub> = S<sub>W</sub> q̈。最终，式（19）变为<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/5R575-606.png"><img style="width:min(100%,461px)" src="../assets/facsimile/5R575-606.png" alt="式20 · PDF 第 5 页" width="839" height="86" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

这就给出了车轮在地面滚动的动力学非完整约束。虽然约束是相对于 W 点定义的，但推导中用到了 r<sub>WC</sub>，故仍需知道接触点 C 的位置。接触点位于轮缘，所以 W 到 C 的距离为已知常数 r。由 r<sub>WC</sub> = r̂<sub>WC</sub> r 可知，只需求出其单位方向向量 r̂<sub>WC</sub>。由轮轴 ŷ<sub>W</sub> 与地面法向 ẑ<sub>I</sub> 定义车轮前进方向 ĥ<sub>W</sub> = ŷ<sub>W</sub> × ẑ<sub>I</sub>，再计算 r̂<sub>WC</sub> = ŷ<sub>W</sub> × ĥ<sub>W</sub> = ŷ<sub>W</sub> × (ŷ<sub>W</sub> × ẑ<sub>I</sub>)。<span class="loc"><a href="../original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

4）笛卡尔空间运动跟踪。运动规划器输出的是由降阶模板模型生成的笛卡尔空间轨迹。全身控制器需尽可能准确地跟踪它们。根据期望轨迹定义指令加速度如下。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/6L463-482.png"><img style="width:min(100%,405px)" src="../assets/facsimile/6L463-482.png" alt="式21 · PDF 第 6 页" width="737" height="48" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

X*、Ẋ*、Ẍ* 为期望位姿、速度、加速度。X、Ẋ 为受控坐标系的当前位姿与速度。E(X*, X) 给出 SE(3) 上两个位姿的误差，K<sub>P</sub>、K<sub>D</sub> 为反馈增益矩阵。任务空间指令加速度与关节空间加速度的关系为<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="../assets/facsimile/6L543-563.png"><img style="width:min(100%,306px)" src="../assets/facsimile/6L543-563.png" alt="式22 · PDF 第 6 页" width="557" height="47" loading="lazy"></a><span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

J<sub>T</sub> 表示任务雅可比矩阵。对于质心任务，它是质心动量矩阵。对于摆动足跟踪，它就是摆动足雅可比矩阵。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

## V 仿真

有了运动规划器和全身控制器，就可以为双轮足机器人生成运动。我们先根据各自的模板单独生成滚动和步行，再用混合运动验证二者的组合。我们设计了两种场景来说明混合运动模式的实用性。仿真在扩展 Bullet 物理引擎的 Python 模块 PyBullet [26] 中进行。所用机器人是给人形机器人 COMAN+ [27] 的下半身加上车轮得到的。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

### V-A 滚动

滚动是双轮足机器人最基本的运动模式，机器人靠车轮滚行。全过程双轮着地，换言之只有双支撑相。没有单支撑的明显好处是无需处理侧向平衡。缺点是只能在相对规整的地形上行驶，遇到较大障碍就得重新规划路线，绕道而行。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/6W78-358.png"><img src="../assets/facsimile/6W78-358.png" alt="图6 · PDF 第 6 页" width="1693" height="945" loading="lazy"></a>

图 6　平地滚动（上排）与不平地形滚动（下排）。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

图 6 上排展示了仿真运动。连续画面中，机器人从静止加速至给定的期望速度 1.0 m/s。这里将权重调为 Q = diag([1 10⁴ 1 10³])、R = 10，使机器人运动更激进。从上排第三幅图可以看到，机器人几乎完全伸直双腿，以尽可能增加质心加速度。前进方向的质心速度详见图 7。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a> · <a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/6R588-694.png"><img src="../assets/facsimile/6R588-694.png" alt="图7 · PDF 第 6 页" width="770" height="272" loading="lazy"></a>

图 7　滚行时的质心速度轨迹（蓝色），绿色虚线表示给规划器的期望速度。<span class="loc"><a href="../original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

为进一步检验控制系统的鲁棒性，我们在场景中加入起伏地面，重复同一动作，见图 6 下排。地形用柏林噪声生成，最大高度 0.08 m。机器人并不知道地形信息，但仍能通过。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### V-B 步行

步行是另一种基本运动模式。这里把两个轮子都视作点足，机器人借此迈步，两个轮子均不连续旋转。另外，如第 III-C 节所述，步行时只考虑单支撑。图 10 展示了步行动作。尽管这里只演示侧向运动，车轮只能提供点支撑，所以仍须处理前向平衡。为实现三维步行，我们将两个方向的欠驱动 LIPM 组合起来，细节见先前工作 [10]。原地踏步时只需把两个方向的期望速度都设为零。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7L521-594.png"><img src="../assets/facsimile/7L521-594.png" alt="图10 · PDF 第 7 页" width="819" height="192" loading="lazy"></a>

图 10　步行运动。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### V-C 混合运动

混合运动结合了滚动与步行。其接触序列与步行相同，见图 3。接地轮向前滚动，同时推动机器人侧向运动。空中车轮跟踪为轮心定义的轨迹，其旋转则由最小力矩任务处理。为展示这一模式的实用性，我们设计了两种场景。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

第一种场景中，前方的障碍挡住机器人一半的去路。机器人仍能迈过障碍，另一侧接地轮则继续滚行。图 8 展示了跨越过程。障碍高等于轮半径，长、宽均为 0.5 m。由于高度，直接滚过去很难。由于长度，步行跨过也很难。而混合运动可以完成这一动作，并且这种模式下的“步长”与机器人速度成正比。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7W79-205.png"><img src="../assets/facsimile/7W79-205.png" alt="图8 · PDF 第 7 页" width="1752" height="407" loading="lazy"></a>

图 8　双轮足机器人跨越障碍。障碍尺寸为 0.5 × 0.5 × 0.08 m，轮半径为 0.08 m，当前速度约为 4.5 m/s。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

第二种场景在机器人前方设置高得多的屏障。采用混合模式，机器人可以在向前滚行时向旁边迈步，无需转向绕过屏障，见图 9。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan figure" target="_blank" rel="noopener" href="../assets/facsimile/7W230-362.png"><img src="../assets/facsimile/7W230-362.png" alt="图9 · PDF 第 7 页" width="1752" height="412" loading="lazy"></a>

图 9　双轮足机器人不转向绕过屏障。<span class="loc"><a href="../original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

上述仿真表明，混合运动确实为机器人穿行杂乱环境提供了更多可能。另一个可能但未演示的场景是迈过地面上的窄沟。总之，混合运动让双轮足机器人更接近真实环境的使用需求，在日常生活中可能很有用。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## VI 结论与未来工作

本文展示了如何用所提框架生成滚动、步行以及混合运动。实现方法是把解耦的滚动与步行动作组合起来。我们提出用 Cart-LIPM 和欠驱动 LIPM 分别为这两种运动建模。模型的线性使运动规划能实时进行，支持快速在线 MPC，显著增强了运动鲁棒性。最后，我们展示了混合运动的实用性。不过，这一组合方法受到模板模型的限制，例如要求质心高度恒定，故难以实现跳跃等更具动态性的动作，而跳跃在某些情况下可能十分有效。本文只组合了不同方向上的解耦运动。实际上，同一方向内也能组合，例如沿前向滚动方向也可以组合滚动和步行。另一个本文未讨论的问题是转向控制，尤其值得在混合运动场景下进一步探索。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## 致谢

本研究由英国工程与自然科学研究委员会（EPSRC）资助的未来空间人工智能与机器人中心（FAIR-SPACE，EP/R026092/1）支持。作者感谢 Traiko Dinev、Vladimir Ivan、Matt Timmons-Brown 和 Daniel Gordon 对本文写作提出的建议。<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## 参考文献

<a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/8L562-737.png"><img src="../assets/facsimile/8L562-737.png" alt="参考文献1–27 · PDF 第 8 页" width="846" height="582" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="../assets/facsimile/8R83-737.png"><img src="../assets/facsimile/8R83-737.png" alt="参考文献1–27 · PDF 第 8 页" width="860" height="2249" loading="lazy"></a>

参考文献1–27<span class="loc"><a href="../original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>
