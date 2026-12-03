# 柔性机械臂抑振的数据驱动输入整形

Jarkko Kotaniemi、Janne Saukkoriipi、Shuai Li、Markku Suomalainen

## 摘要

本文提出一种简单而有效的数据驱动方法，为输入整形器设定参数，以抑制柔性机械臂的残余振动。通过对预先测得的残余振动数据进行插值，可在机器人工作空间内自适应地调节参数。输入整形将一组脉冲与期望输入指令卷积，生成能够减小振动的整形指令。这些脉冲在材料中激发波动，以抵消系统的固有振动。作者在由多种材料制成的 3D 打印柔性机械臂上验证了该方法，发现它可以显著减小残余振动。

关键词：输入整形、软体机器人控制、振动抑制。

## I. 引言

运动结束后产生的残余振动会降低机器人精度、缩短使用寿命并影响结构完整性 [1]。软体机器人的振幅比传统机器人更大，甚至可能导致系统失稳 [2]，因此多数应用需要增加阻尼或抑制振动。若从控制层面消除振动，就可以在保持精度的同时，让软体或刚性机器人的结构更轻、更柔顺。

机器人尺寸越大，减轻结构重量的收益就越明显。要让大尺寸机器人保持刚度，通常要增加大量支撑，使其相比刚度相近的小型机器人更重。更大的载荷也会使高刚度机器人变形，尤其是在机械臂较长时。软体机器人有意降低了结构刚度，因而更容易振动 [3]。这类机器人适合需要轻柔操作或人机近距离接触的场合，但其控制也更复杂，受到越来越多的关注 [4]。

传统机械臂设计强调通过刚性保障操作精度，但提高刚度往往增加重量和成本。输入整形可以让较轻、刚度较低的结构仍达到任务精度。在协作机器人、移动平台或无人机等不宜使用重型机械臂的应用中，柔性结构还可改善工作空间内人员的安全性。

输入整形修改原始运动指令 [5]，把信号分成多个分量，并按目标振动的半周期设置时间延迟。延迟分量激起的振动与原振动相消，降低乃至消除结构固有频率处的振动。增加的延迟会略微延长运动时间，已有研究报告振幅下降超过 95% [5]，同时结构稳定性提高。多个具有不同延迟的整形器还能串联，以同时处理多个频率 [6]。

虽然确定机械臂固有频率需要外部传感器，本方法在运行时仍是纯前馈的。外部传感器仅在调参阶段使用，从而简化持续运行所需的硬件，减少故障点。下文主要与前馈方法比较。该方法只需要固有频率信息，因而可以省去复杂的系统建模。

本文在 3D 打印的柔性机械臂上加入一个通过测量数据自适应调参的输入整形器，显著降低了振动。用传感器测得的真实响应代替物理模型预测，可避开打印设置及不同厂商材料性能引起的不确定性。在若干关键位置求出参数后，可对其余位置插值 [7]。将末端加速度作傅里叶变换，可从频谱中辨识各模态的固有频率。整形器的两个参数分别是相应频率的半周期和该半周期内反映振动幅值变化的阻尼因子。轻阻尼系统的阻尼因子近似为 1。

## II. 相关工作

输入整形是前馈抑振的一种方法。有限脉冲响应（FIR）滤波器等传统滤波器及控制器设计已在机械系统 [8] 和机器人 [9] 中使用多年。早期比较表明，输入整形可能比陷波或低通滤波更快地抑制振动 [10]。较新的研究也报道了其他方法的良好结果，例如通过估计运动获得无需额外传感器的反馈 [11]，或采用基于模型的控制 [12]。输入整形不需要复杂的机械臂模型或持续反馈，仍是值得研究的前馈方法。

输入整形算法彼此相近，主要差异在于参数如何确定，通常分为基于模型和数据驱动两类。对于简化的单自由度对象，例如三维龙门起重机的防摆控制 [13]，建模通常较容易。对较复杂的系统也有成功案例，包括基于弹性动力学模型为柔性机械臂设计自适应整形器 [14]，以及依据惯量构建动力学估计器，在 UR5e 工业机械臂上用时变输入整形抑振 [15]。

面向线性时不变系统的常规输入整形难以直接应用于非线性机器人，因为运动会改变质量分布，各关节的等效惯量以及由等效惯量和柔度决定的共振频率随姿态变化。已有研究使用迭代学习控制 [16]，或根据决策树 [17] 和神经网络 [18] 的实时输出来选取参数。多轴机器人也可通过陷波滤波抑振。理论上，无限脉冲响应（IIR）陷波滤波器需无限长的时间完全消除残余振动，而属于 FIR 的输入整形可以在有限时间内实现抑振。本文以插值随姿态更新整形器参数，设计上比文献 [16] 的固定选参更能贴合姿态，计算量也低于文献 [17]、[18] 的方法。

## III. 机械臂设计

作者开发了一台柔性连杆机械臂，主要供采样无人机搭载。其轻质柔性结构适合作为输入整形的测试平台。为提高测试难度，作者将其中一个连杆更换为较软材料。多材料 3D 打印件的材料特性存在不确定性，传统结构建模和整形器参数辨识较难，适合采用数据驱动方法。

机械臂使用 Dynamixel XH540 和 XH430 舵机。第一关节采用功率较高的 XH540，第二关节采用速度较高而功率较低的 XH430。前两个关节由聚乳酸（PLA）3D 打印，具有一定柔性，同时比末端连杆更硬。末端连杆由热塑性聚氨酯（TPU）打印，材料更接近橡胶，柔性明显更高，固有频率也不同。末端连杆可附加配重以测试不同情形，结构见图 1。

在机械臂末端安装加速度计，用于测量调参阶段的振动，运行时无需该传感器。

<img src="assets/figures/fig-01-1.png" loading="lazy" alt="图 1">

图 1. 输入整形实验所用的机械臂结构，标出了关节和连杆。

## IV. 输入整形

### IV-A. 控制方案

输入整形是压制轻阻尼系统振动的一种技术。 我们关注[5]的工作。 在此处设计的灵活结构中，让电动机输入信号以<math alttext="u(t)" display="inline" intent=":literal"><semantics><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">u(t)</annotation></semantics></math>表示，系统响应以<math alttext="y(t)" display="inline" intent=":literal"><semantics><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y(t)</annotation></semantics></math>表示。 反应<math alttext="y(t)" display="inline" intent=":literal"><semantics><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y(t)</annotation></semantics></math>由两个部分组成:理想的机器人运动<math alttext="y_{1}(t)" display="inline" intent=":literal"><semantics><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y_{1}(t)</annotation></semantics></math>和不理想的振动<math alttext="y_{2}(t)" display="inline" intent=":literal"><semantics><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y_{2}(t)</annotation></semantics></math>,因此

<div class="eq-row"><math alttext="y(t)=y_{1}(t)+y_{2}(t)" display="block" intent=":literal"><semantics><mrow><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><mo>=</mo><mrow><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow></mrow><annotation encoding="application/x-tex">y(t)=y_{1}(t)+y_{2}(t)</annotation></semantics></math><span class="eq-number">(1)</span></div>

如果输入信号延迟一个时间<math alttext="T_{0}" display="inline" intent=":literal"><semantics><msub><mi>T</mi><mn>0</mn></msub><annotation encoding="application/x-tex">T_{0}</annotation></semantics></math>,输出也会延迟同样数量。 具体地说，在投入<math alttext="u(t-T_{0})" display="inline" intent=":literal"><semantics><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><msub><mi>T</mi><mn>0</mn></msub></mrow><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">u(t-T_{0})</annotation></semantics></math>的情况下，相应的产出是:

<div class="eq-row"><math alttext="y(t-T_{0})=y_{1}(t-T_{0})+y_{2}(t-T_{0})," display="block" intent=":literal"><semantics><mrow><mrow><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><msub><mi>T</mi><mn>0</mn></msub></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>=</mo><mrow><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><msub><mi>T</mi><mn>0</mn></msub></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><msub><mi>T</mi><mn>0</mn></msub></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow></mrow><mo>,</mo></mrow><annotation encoding="application/x-tex">y(t-T_{0})=y_{1}(t-T_{0})+y_{2}(t-T_{0}),</annotation></semantics></math><span class="eq-number">(2)</span></div>

显示系统时间变化性能。 重要的是，对于振动，如果我们选择<math alttext="T_{0}=\frac{T}{2}" display="inline" intent=":literal"><semantics><mrow><msub><mi>T</mi><mn>0</mn></msub><mo>=</mo><mfrac><mi>T</mi><mn>2</mn></mfrac></mrow><annotation encoding="application/x-tex">T_{0}=\frac{T}{2}</annotation></semantics></math>,其中<math alttext="T" display="inline" intent=":literal"><semantics><mi>T</mi><annotation encoding="application/x-tex">T</annotation></semantics></math>是振动期，由于振动的对称性，振动部分<math alttext="y_{2}(t-T/2)" display="inline" intent=":literal"><semantics><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y_{2}(t-T/2)</annotation></semantics></math>将与<math alttext="y_{2}(t)" display="inline" intent=":literal"><semantics><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y_{2}(t)</annotation></semantics></math>处于精确的反相。 考虑到逐渐减少<math alttext="y_{2}(t)" display="inline" intent=":literal"><semantics><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y_{2}(t)</annotation></semantics></math>振幅的拦坝效应，我们可以将这一点表述为:

<div class="eq-row"><math alttext="-k_{0}\cdot y_{2}(t-T/2)=y_{2}(t)," display="block" intent=":literal"><semantics><mrow><mo>−</mo><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><msub><mi>y</mi><mn>2</mn></msub><mrow><mo stretchy="false">(</mo><mi>t</mi><mo>−</mo><mi>T</mi><mo>/</mo><mn>2</mn><mo stretchy="false">)</mo></mrow><mo>=</mo><msub><mi>y</mi><mn>2</mn></msub><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow><mo>,</mo></mrow><annotation encoding="application/x-tex">-k_{0}\cdot y_{2}(t-T/2)=y_{2}(t),</annotation></semantics></math><span class="eq-number">(3)</span></div>

其中<math alttext="k_{0}" display="inline" intent=":literal"><semantics><msub><mi>k</mi><mn>0</mn></msub><annotation encoding="application/x-tex">k_{0}</annotation></semantics></math>是震级因子，表示震级在<math alttext="T/2" display="inline" intent=":literal"><semantics><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">T/2</annotation></semantics></math>的时间间隔内减小。 在弱坝系中，这种减速一般很小，因此<math alttext="k_{0}" display="inline" intent=":literal"><semantics><msub><mi>k</mi><mn>0</mn></msub><annotation encoding="application/x-tex">k_{0}</annotation></semantics></math>大约等于1. 因此，我们可以得出结论:

<div class="eq-row"><math alttext="\displaystyle k_{0}\cdot y(t-T/2)+y(t)" display="inline" intent=":literal"><semantics><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow><mo>+</mo><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><annotation encoding="application/x-tex">\displaystyle k_{0}\cdot y(t-T/2)+y(t)</annotation></semantics></math><span class="eq-number">(4)</span></div><div class="eq-row"><math alttext="\displaystyle=" display="inline" intent=":literal"><semantics><mo>=</mo><annotation encoding="application/x-tex">\displaystyle=</annotation></semantics></math><math alttext="\displaystyle k_{0}\cdot(y_{1}(t-T/2)+y_{2}(t-T/2))+(y_{1}(t)+y_{2}(t))" display="inline" intent=":literal"><semantics><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mo stretchy="false">(</mo><mrow><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><mo stretchy="false">(</mo><mrow><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">\displaystyle k_{0}\cdot(y_{1}(t-T/2)+y_{2}(t-T/2))+(y_{1}(t)+y_{2}(t))</annotation></semantics></math><span class="eq-number"></span></div><div class="eq-row"><math alttext="\displaystyle=" display="inline" intent=":literal"><semantics><mo>=</mo><annotation encoding="application/x-tex">\displaystyle=</annotation></semantics></math><math alttext="\displaystyle k_{0}\cdot y_{1}(t-T/2)+y_{1}(t)+(k_{0}\cdot y_{2}(t-T/2)+y_{2}(t))" display="inline" intent=":literal"><semantics><mrow><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><mo stretchy="false">(</mo><mrow><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><msub><mi>y</mi><mn>2</mn></msub></mrow><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>2</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">\displaystyle k_{0}\cdot y_{1}(t-T/2)+y_{1}(t)+(k_{0}\cdot y_{2}(t-T/2)+y_{2}(t))</annotation></semantics></math><span class="eq-number"></span></div><div class="eq-row"><math alttext="\displaystyle=" display="inline" intent=":literal"><semantics><mo>=</mo><annotation encoding="application/x-tex">\displaystyle=</annotation></semantics></math><math alttext="\displaystyle k_{0}\cdot y_{1}(t-T/2)+y_{1}(t)." display="inline" intent=":literal"><semantics><mrow><mrow><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>+</mo><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><mo lspace="0em">.</mo></mrow><annotation encoding="application/x-tex">\displaystyle k_{0}\cdot y_{1}(t-T/2)+y_{1}(t).</annotation></semantics></math><span class="eq-number"></span></div>

鉴于系统在弹性结构的操作点附近是线性的，<math alttext="k_{0}\cdot y(t-T/2)+y(t)" display="inline" intent=":literal"><semantics><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow><mo>+</mo><mrow><mi>y</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><annotation encoding="application/x-tex">k_{0}\cdot y(t-T/2)+y(t)</annotation></semantics></math>与输入信号的响应相对应。

<div class="eq-row"><math alttext="k_{0}\cdot u(t-T/2)+u(t)." display="block" intent=":literal"><semantics><mrow><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow><mo>+</mo><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><mo lspace="0em">.</mo></mrow><annotation encoding="application/x-tex">k_{0}\cdot u(t-T/2)+u(t).</annotation></semantics></math><span class="eq-number">(5)</span></div>

如果想要的机器人运动<math alttext="y_{1}(t)" display="inline" intent=":literal"><semantics><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">y_{1}(t)</annotation></semantics></math>比振动明显慢很多，那么我们可以合理地假设<math alttext="y_{1}(t-T/2)\approx y_{1}(t)" display="inline" intent=":literal"><semantics><mrow><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow><mo>≈</mo><mrow><msub><mi>y</mi><mn>1</mn></msub><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><annotation encoding="application/x-tex">y_{1}(t-T/2)\approx y_{1}(t)</annotation></semantics></math>. 这导致了输入<math alttext="k_{0}\cdot u(t-T/2)+u(t)" display="inline" intent=":literal"><semantics><mrow><mrow><msub><mi>k</mi><mn>0</mn></msub><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow><mo>+</mo><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow><annotation encoding="application/x-tex">k_{0}\cdot u(t-T/2)+u(t)</annotation></semantics></math>产生<math alttext="(k_{0}+1)\cdot y_{1}(t)" display="inline" intent=":literal"><semantics><mrow><mrow><mrow><mo stretchy="false">(</mo><mrow><msub><mi>k</mi><mn>0</mn></msub><mo>+</mo><mn>1</mn></mrow><mo rspace="0.055em" stretchy="false">)</mo></mrow><mo rspace="0.222em">⋅</mo><msub><mi>y</mi><mn>1</mn></msub></mrow><mo lspace="0em" rspace="0em">​</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">(k_{0}+1)\cdot y_{1}(t)</annotation></semantics></math>的响应的结果。 为了实现纯无振动反应，我们可以应用以下形状输入<math alttext="v(t)" display="inline" intent=":literal"><semantics><mrow><mi>v</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><annotation encoding="application/x-tex">v(t)</annotation></semantics></math> :

<div class="eq-row"><math alttext="v(t)=\frac{k_{0}}{1+k_{0}}\cdot u(t-T/2)+\frac{1}{1+k_{0}}\cdot u(t)." display="block" intent=":literal"><semantics><mrow><mrow><mrow><mi>v</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow><mo>=</mo><mrow><mrow><mfrac><msub><mi>k</mi><mn>0</mn></msub><mrow><mn>1</mn><mo>+</mo><msub><mi>k</mi><mn>0</mn></msub></mrow></mfrac><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mrow><mi>t</mi><mo>−</mo><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow></mrow><mo stretchy="false">)</mo></mrow></mrow></mrow><mo>+</mo><mrow><mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo><msub><mi>k</mi><mn>0</mn></msub></mrow></mfrac><mo lspace="0.222em" rspace="0.222em">⋅</mo><mrow><mi>u</mi><mo>⁡</mo><mrow><mo stretchy="false">(</mo><mi>t</mi><mo stretchy="false">)</mo></mrow></mrow></mrow></mrow></mrow><mo lspace="0em">.</mo></mrow><annotation encoding="application/x-tex">v(t)=\frac{k_{0}}{1+k_{0}}\cdot u(t-T/2)+\frac{1}{1+k_{0}}\cdot u(t).</annotation></semantics></math><span class="eq-number">(6)</span></div>

图 2 给出了实现该输入整形器的框图。

<img src="assets/figures/fig-02-1.png" loading="lazy" alt="图 2">

图2:装有<math alttext="k_{1}=\frac{k_{0}}{1+k_{0}}" display="inline" intent=":literal"><semantics><mrow><msub><mi>k</mi><mn>1</mn></msub><mo>=</mo><mfrac><msub><mi>k</mi><mn>0</mn></msub><mrow><mn>1</mn><mo>+</mo><msub><mi>k</mi><mn>0</mn></msub></mrow></mfrac></mrow><annotation encoding="application/x-tex">k_{1}=\frac{k_{0}}{1+k_{0}}</annotation></semantics></math>,<math alttext="k_{2}=\frac{1}{1+k_{0}}" display="inline" intent=":literal"><semantics><mrow><msub><mi>k</mi><mn>2</mn></msub><mo>=</mo><mfrac><mn>1</mn><mrow><mn>1</mn><mo>+</mo><msub><mi>k</mi><mn>0</mn></msub></mrow></mfrac></mrow><annotation encoding="application/x-tex">k_{2}=\frac{1}{1+k_{0}}</annotation></semantics></math>的输入整形器的执行区块图，以及震动期一半时间的延迟时间。

当输入整形器被参数化，通过将延迟设定为相应频率的半段来降低频率<math alttext="1.7" display="inline" intent=":literal"><semantics><mn>1.7</mn><annotation encoding="application/x-tex">1.7</annotation></semantics></math>Hz时，输入整形器的频率响应如图3所示。 在这个特定频率上有明显的抑制作用。

<img src="assets/figures/fig-03-1.jpg" loading="lazy" alt="图 3">

图 3. 波特图显示在 1.7 Hz 处存在明显衰减。

整形器在与目标频率相关的其他谐波处也会产生衰减（图 4）。本应用只需降低振动，且整形器不会在这些谐波处放大振动，因此这些衰减不构成问题。

<img src="assets/figures/fig-04-1.png" loading="lazy" alt="图 4">

图 4. 较宽频率范围内的波特图，显示输入整形器频率响应中的谐波结构。

### IV-B. 参数调节

为震动减震，选择输入整形器的参数<math alttext="T_{0}" display="inline" intent=":literal"><semantics><msub><mi>T</mi><mn>0</mn></msub><annotation encoding="application/x-tex">T_{0}</annotation></semantics></math>和<math alttext="k_{0}" display="inline" intent=":literal"><semantics><msub><mi>k</mi><mn>0</mn></msub><annotation encoding="application/x-tex">k_{0}</annotation></semantics></math>,以便与系统的固有振动频率和起坝系数相匹配。 可用数据驱动的方法在几个关键位置测量系统的频率响应，从测量中计算出参数。 利用从工作空间内几个职位收集到的信息，其余部分可以内插。 需要发现的最重要参数是不同振动模式的频率。 振动运动后振动的加速测量通过离散的傅里叶变换得到，以获得加速度的频谱。 频率随着机器人手臂的移动及其质量中心随其移动而逐渐变化。

可按下列顺序确定输入整形器的参数。

1. 在机器人的预期工作范围内选取关键位置。

2. 让机器人运动至这些位置，记录停下后的加速度以测量残余振动。

3. 对测量数据进行傅里叶变换，获得频谱。

4. 提取频谱峰值所在的频率（图 6）。当前需要人工提取，后续可实现自动化。

5. 将频率与相应位置关联，建立映射（图 8）。

6. 当机器人需移动至映射范围内的新位置时，对运动终点的频率插值，并据此更新整形参数。

输入整形器的两个主要参数是方程式2中提及的时滞<math alttext="T_{0}" display="inline" intent=":literal"><semantics><msub><mi>T</mi><mn>0</mn></msub><annotation encoding="application/x-tex">T_{0}</annotation></semantics></math>和方程式3中提及的加坝因子<math alttext="k_{0}" display="inline" intent=":literal"><semantics><msub><mi>k</mi><mn>0</mn></msub><annotation encoding="application/x-tex">k_{0}</annotation></semantics></math>. <math alttext="T_{0}" display="inline" intent=":literal"><semantics><msub><mi>T</mi><mn>0</mn></msub><annotation encoding="application/x-tex">T_{0}</annotation></semantics></math>又称<math alttext="T/2" display="inline" intent=":literal"><semantics><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">T/2</annotation></semantics></math>. 通过正确选择这些参数，理论上，振动将被完全取消。 在实践中，很难找到确切的值，因为系统的反应取决于许多外部因素，如控制系统的延迟。 使参数的值足够接近，仍会导致振动的巨大，但不是总的减少。 使用线性插值，即使运动处于先前选定的关键位置之间的位置，也可以以合理的准确性计算参数。 由于图8和图9中的绘图显示，这种变化至少似乎是可以局部线性的，因此也可以对参数进行外推。

所选参数被放入方程式6中，该方程式在图2中也显示为块图。 在一个薄弱的系统，如所呈现的系统，<math alttext="k_{0}" display="inline" intent=":literal"><semantics><msub><mi>k</mi><mn>0</mn></msub><annotation encoding="application/x-tex">k_{0}</annotation></semantics></math>可以被假定为1. <math alttext="T/2" display="inline" intent=":literal"><semantics><mrow><mi>T</mi><mo>/</mo><mn>2</mn></mrow><annotation encoding="application/x-tex">T/2</annotation></semantics></math>是固有频率的半衰期。 运动的输入信号通过方程反馈，其输出被发送到伺服器。 由此产生的运动抑制了残余振动。 输入信号可以是速度指令或位置指令。 运动的实际速度并不重要。 无论何时要进行新的运动，前一个顺序的第6步都会再次进行。

## V. 实现与结果

利用成本较低的 MPU6050 惯性测量单元（IMU）测量机械臂末端加速度，辨识固有频率（图 5）。频域分析关注加速度的变化，因而不要求绝对测量值非常精确。实验将机械臂及 IMU 布置为在水平面测量，以减小重力影响并隔离特定测量轴，避免其他振动混入。另用 NDI Vega XT 激光跟踪仪测量末端位置，在运动中及运动结束后采集数据以验证抑振效果。

<img src="assets/figures/fig-05-1.png" loading="lazy" alt="图 5">

图 5. 实验装置。机械臂末端的橙色盒子是 IMU，右上方是激光跟踪仪。跟踪仪跟踪 IMU 下方的激光反射器。

实验向两个关节发送关节位置指令。首先发送未经整形的阶跃指令，从各位置在指令结束后的加速度数据中计算固有频率，建立频率与关节位置的映射。随后选定一个目标位置，从映射插值得到其频率，用它设置整形器，对关节位置阶跃信号整形。测量该情形下的振动，并与同一位置未经整形的结果比较。

实验中观察到两个清晰的振动模态（图 6）。最低频模态是机械臂从基座起振。第二个模态是由不同材料制成的末段连杆从最后一个关节起振。

<img src="assets/figures/fig-06-1.png" loading="lazy" alt="图 6">

图 6. 频谱中的两个振动模态，一阶频率为 1.9 Hz，二阶为 3.8 Hz。第一、第二关节分别位于 45° 和 60°。

两个关节各在 0° 到 90° 内取四个位置，共组成 16 个测量点，得到两阶模态的频率映射（图 8、9）。机械臂姿态变化时，质心及形状随之改变，导致振动模态频率变化。可以在已有测点之间对频率插值。图中 A、B、C 是用来测量频率的运动终点，两关节角分别为 A（45°，45°）、B（15°，15°）和 C（75°，60°），姿态见图 7。

<img src="assets/figures/fig-07-1.png" loading="lazy" alt="图 7"><img src="assets/figures/fig-07-2.png" loading="lazy" alt="图 7"><img src="assets/figures/fig-07-3.png" loading="lazy" alt="图 7">

图 7. 机械臂测试姿态。（a）A 点两关节角为 45° 和 45°。（b）B 点为 15° 和 15°。（c）C 点为 75° 和 60°。

<img src="assets/figures/fig-08-1.png" loading="lazy" alt="图 8">

图 8. 一阶振动模态频率随关节位置的变化，图中标出了 A、B、C 三个姿态。

<img src="assets/figures/fig-09-1.png" loading="lazy" alt="图 9">

图 9. 二阶振动模态频率随关节位置的变化。为便于观察，关节 2 的数值方向与图 8 相反。图中标出了 A、B、C 三个姿态。

两阶明显振动都需要抑制。将两个输入整形器串联，使第一个整形器的输出作为第二个的输入，就可以分别针对两个频谱峰。串联的代价是信号延迟增加。

图 10 显示了目标频率处的振幅及频谱峰值减小。高频模态仍有一些残余振动，但减小幅度明显。表 I 中最佳幅值降幅约为 97%。

<img src="assets/figures/fig-10-1.png" loading="lazy" alt="图 10">

图 10. 使用和不使用输入整形器时的频谱对比。两个关节均从 0° 移到 45°，即 A 点。

图 11 对比了 A 点使用和不使用输入整形器时激光跟踪仪测得的振幅。

<img src="assets/figures/fig-11-1.png" loading="lazy" alt="图 11">

图 11. 使用和不使用输入整形器时，激光跟踪仪测得的末端振幅时程。两关节均从 0° 移到 45°，即 A 点。

表 I. 残余振动幅值的降幅。<div class="table-scroll"><table><tr><th>位置</th><th>未整形的振幅</th><th>整形后的振幅</th><th>降幅</th></tr><tr><td>A</td><td>304 mm</td><td>29.8 mm</td><td>90.2%</td></tr><tr><td>B</td><td>387 mm</td><td>11.1 mm</td><td>97.1%</td></tr><tr><td>C</td><td>218 mm</td><td>36.4 mm</td><td>83.3%</td></tr></table></div>

## VI. 结论

本文提出一种数据驱动的自适应输入整形调参方法，用于抑制结构不同于传统机械臂的柔性臂振动，并在采用多种 3D 打印材料的柔性机械臂上展示了效果。

后续将把同一流程扩展至更多关节和维度。为增加自由度并实现末端在各空间方向上的平动与转动，需要更完整的三维加速度分析。振动模态也会沿不同方向出现，因而要建立各关节运动与所引发振动的对应关系。下一步将研究如何测量并抵消六自由度机械臂的各种振动，并考虑运行时更新整形器以及在测量区域外外推参数。已有迭代学习方法也可考虑纳入该系统。

本研究使用小型机械臂，作者认为同一方法也可推广至大型系统。未来将研究如何控制搬运数吨重物的机械臂。在这种尺度及载荷下，即使结构坚固的系统也会出现明显柔性。

部分研究在 EUROfusion 联盟框架内开展，由欧盟通过 Euratom 研究与培训计划资助（资助协议编号 101052200 — EUROfusion）。

## 参考文献

[1] Ameer Hamza Khan and Shuai Li. Sliding mode control with pid sliding surface for active vibration damping of pneumatically actuated soft robots. IEEE Access, 8:88793–88800, 2020.

[2] Bruno Siciliano and Oussama Khatib, editors. Springer Handbook of Robotics. Springer, Berlin, Heidelberg, 2008.

[3] Thomas George Thuruthel, Mariangela Manti, Egidio Falotico, Matteo Cianchetti, and Cecilia Laschi. Induced vibrations of soft robotic manipulators for controller design and stiffness estimation. In 2018 7th IEEE International Conference on Biomedical Robotics and Biomechatronics (Biorob), pages 550–555, 2018.

[4] Chang Tai Kiang, Andrew Spowage, and Chan Kuan Yoong. Review of control and sensor system of flexible manipulator. Journal of Intelligent &amp; Robotic Systems, 77:187–213, 2015.

[5] N. C. Singer and W. P. Seering. Preshaping Command Inputs to Reduce System Vibration. Journal of Dynamic Systems, Measurement, and Control, 112(1):76–82, 03 1990.

[6] Chul-Goo Kang and Brian Byunghyun Kang. Multi-mode input shapers for eliminating residual vibrations. JMST Advances, pages 1–10, 2024.

[7] Toni Cvitanic, Vinh Nguyen, and Shreyes N. Melkote. Pose optimization in robotic machining using static and dynamic stiffness models. Robotics and Computer-Integrated Manufacturing, 66:101992, 2020.

[8] Otto JM Smith. Posicast control of damped oscillatory systems. Proceedings of the IRE, 45(9):1249–1255, 1957.

[9] D Economou, C Lee, Constantinos Mavroidis, and Ioannis Antoniadis. Robust vibration suppression in flexible payloads carried by robot manipulators using digital filtering of joint trajectories. In Intl. Symposium on Robotics and Automation, volume 244, page 249, 2000.

[10] William Singhose and Joshua Vaughan. Reducing vibration by digital filtering and input shaping. IEEE Transactions on Control Systems Technology, 19(6):1410–1420, 2010.

[11] Kazuaki Ito and Makoto Iwasaki. State feedback-based vibration suppression for multi-axis industrial robot with posture change. In IECON 2016-42nd Annual Conference of the IEEE Industrial Electronics Society, pages 5119–5124. IEEE, 2016.

[12] Bin Huang, Yahui Gan, Fang Fang, Bo Zhou, and Xianzhong Dai. Research on vibration suppression for industrial robots based on dynamic feedforward control. In 2024 43rd Chinese Control Conference (CCC), pages 4398–4403. IEEE, 2024.

[13] MA Ahmad, RMT Raja Ismail, MS Ramli, NM Abd Ghani, and N Hambali. Investigations of feed-forward techniques for anti-sway control of 3-d gantry crane system. In 2009 IEEE Symposium on Industrial Electronics &amp; Applications, volume 1, pages 265–270. IEEE, 2009.

[14] Thomas Solatges, Sébastien Rubrecht, Mathieu Rognant, and Philippe Bidaud. Adaptive input shaper design for flexible robot manipulators. In 2017 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), pages 444–449, 2017.

[15] Dan Kielsholm Thomsen, Rune Søe-Knudsen, Ole Balling, and Xuping Zhang. Vibration control of industrial robot arms by multi-mode time-varying input shaping. Mechanism and Machine Theory, 155:104072, 2021.

[16] Juyi Park, Pyung-Hun Chang, Hyung-Soon Park, and Eunjeong Lee. Design of learning input shaping technique for residual vibration suppression in an industrial robot. IEEE/ASME Transactions on Mechatronics, 11(1):55–65, 2006.

[17] Mehmet Mert İlman, Şahin Yavuz, and Pelin Yildirim Taser. Generalized input preshaping vibration control approach for multi-link flexible manipulators using machine intelligence. Mechatronics, 82:102735, 2022.

[18] Michael Newman, Kaiyue Lu, and Matt Khoshdarregi. Suppression of robot vibrations using input shaping and learning-based structural models. Journal of Intelligent Material Systems and Structures, 32(9):1001–1012, 2021.
