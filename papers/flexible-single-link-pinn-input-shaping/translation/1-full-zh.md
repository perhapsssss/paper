# 基于物理信息神经网络的柔性单连杆机器人抑振输入整形

Tingfeng Li、Tengfei Xiao

## 摘要

柔性机械臂具有非线性时空动力学，因而难以抑制振动。本文提出一种基于物理信息神经网络（PINN）的输入整形方法。通过包含物理模型约束和振动模态条件的损失函数对神经网络开展两阶段训练，求得使残余振动尽可能小的输入整形参数。该方法可借助计算资源处理多阶振动模态信息，在计算效率和抑振效果方面优于文中比较的传统输入整形方法。多项仿真验证了该方法的有效性，并显示了它处理柔性机器人复杂控制任务的潜力。

## 1. 引言

由于技术进步和工业生产需求不断增加[1],机器人武器的应用越来越普遍. 然而,常规僵硬的机器人武器由于物理结构固有的僵硬性,在试图在复杂环境中进行复杂操作时遇到了相当大的困难。 这些困难包括灵活性和适应性受到限制,这可能导致表现欠佳,甚至无法完成需要高度精确和适应性的任务。 灵活机器人武器被提议作为一种解决办法,在确保操作准确性的同时,为各种复杂环境提供更大的适应能力[2]。 它们可以自行变形,绕过障碍物,并适应不同的形状,使其适合常规僵硬武器会挣扎的应用。 这些装置用于灵活航天器[3,4]、最低侵入性手术[5,6]和精度和灵活性至高的自动化制造工艺[7]等领域。 尽管具有优势,灵活机器人武器的非线性瞬间动态带来了重大的控制挑战,特别是对点对点运动调控、端点轨迹规划和跟踪以及振动抑制等目标而言[8]。 这些挑战要求制定先进的运动规划和控制战略,以充分利用灵活机器人武器的潜力。

在这些挑战中,利用各种运动规划和控制战略,广泛研究了灵活机器人武器的振动抑制问题[8,9]。 这些方法至关重要,因为振动会大大损害灵活机器人系统的性能和精度. 成功的反馈策略,如后退控制[7],滑动模式控制[10],以及过滤反馈线性化[11]等,可以进行实时调整,以减轻灵活臂的不想要的振荡. 可以利用模糊神经网络[12]和强化学习[13]等智能控制方法学习和适应新条件的能力,为灵活机械臂的振动抑制问题提供有力的解决方案. 振动抑制的另一种有希望的方法是输入整形,它先发制人地修改了控制输入,以抵消预期的振动[14,15]。 这可以用作控制器的轨迹规划器,使其与其他振动压制控制方法兼容. 这种方法已成功应用于控制未充分作用的塔式起重机的摇摆,有效控制了不同有效载荷条件下的振动[16]. 马格苏迪等. [17,18]介绍了利用粒子群优化非线性3D起重机模型而改进的输入成形技术,这导致有效载荷摇摆大幅降低. 当这种方法被应用于多模态振动系统时,情况变得更加复杂. 传统方法使用连锁的多个滤波器来解决这些问题。 然而,随着所考虑的模式数目的增加,所需的计算工作将大大增加。 为了有效执行,马苏德和阿尔哈扎[19]提出了频率调制技术,将二模频率调制成闭合式第一模频率的奇数倍数,用主输入整形器解决问题. 汤姆森等人. [20]引入了一种经过修改的级联结构,以核算工业机械臂的两个振动模式.

最近机器学习的进步,特别是深层神经网络,为解决物理学和工程学中复杂的计算问题提供了新的见解. 特别是机器学习方法在优化机械过程,预测系统行为,增强控制策略[21,22,23,24]方面表现出了它们的多功能性和有效性. 在这些方法中,物理学知情神经网络(PINNs)作为解决部分偏微分方程(PDEs)的强大框架出现,可用于描述复杂的spatiental动态. 通过将物理定律直接嵌入神经网络培训过程,PINNs将数据驱动的洞察力与理论模型相结合. Raissi et al. (原始内容存档于2018-09-21). [25] 表明PINN通过尽量减少数据和物理残余物解决前向和反向问题的能力。 随后的发展,如庞等人开发的分数PINN. [26],以及李等人开发的物理知情神经操作器. [27],将PINNs的适用范围扩大到更复杂的领域,包括分数微分方程和高维PDEs. 这一领域的持续创新使PINN能够解决一系列无法通过传统方法有效解决的复杂现象和问题[28,29]. 特别是,PINNs对机械问题的应用与常规方法相比,取得了优异的性能. [30]中的工作表明,PINNs在预测2D和3D固体力学中的迁移和应激场方面是有效,坚固,准确的. PINNs还展示了各种机械系统的参数识别和建模能力[31,32,33]. 基于PINN模型,在[34]中提出了模型预测控制,以解决多链路操纵器的最佳控制问题. 很少尝试将PINN方法应用于灵活机械系统的控制. 尽管如此,PINNs处理spatiotal动态的内在能力及其用于解决PDEs的强大计算资源,使得它们成为灵活机器人系统中振动抑制的一种很有希望的方法.

在本文中,我们用PINN作为解答器,解决灵活单链机器人的输入-成形问题,实现振动抑制. 输入成形计划中的最佳冲动序列是采用两阶段的网络学习方法进行训练的,该方法基于一种包含物理模型知识和振动模式信息的损失功能。 拟议方法的主要好处如下:

1. 输入成形的网络学习:拟议方法利用高效神经网络技术及其强大的计算资源,为振动抑制寻找最佳输入整形器,结果在复杂的运动情景中超过了常规方法2.多模振动抑制:拟议方法通过使用更多模式提高振动抑制的有效性,而随着模式数量的增加,其计算负担仍然可以控制. 3. 直接进取控制设计:最佳冲动序列和网络输出可以直接用于进取控制算法,从而不再需要解决系统问题.

本文件的其余部分编排如下:在第二节中,我们描述了灵活单链机器人的分布式参数系统模型,并讨论了其运动规划问题. 在第3节中,我们详细介绍了拟议的基于PINN的输入指令形状方法。 第4节概述了如何将拟议的PINN解决方案应用于设计向导控制算法。 第5节提供实验验证,我们通过广泛的模拟测试和评价拟议方法的有效性。 最后,我们在第6节总结了我们的调查结果。

## 2. 问题描述

在本文中,我们认为与沿<math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math>-惯性参考坐标系轴<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math>移动的硬式推车保持灵活连接,这与[7]中的型号相同。 目的是从点到点驱动推车,同时尽量压制弹性连接的振动. 图1中的示意图是本文中考虑的灵活制度。 特别是考虑下列理想化和简化. 一,弹性环节假定为统一和对称的,质量密度不变<math display="inline"><semantics>
  <mi>ρ</mi>
</semantics></math>,截面面积一致A,弹性刚度不变<math display="inline"><semantics>
  <mrow>
    <mi>E</mi>
    <mi>I</mi>
  </mrow>
</semantics></math>. 第二,由于弹性链路的横截面区域A相对于长度来说是很小的,l,我们只考虑沿<math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>1</mn>
  </msup>
</semantics></math> - 车体坐标系统的轴线,<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>1</mn>
    </msup>
  </mrow>
</semantics></math> 线的偏移,<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>. 车体坐标系的起源<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>1</mn>
    </msup>
  </mrow>
</semantics></math>,是柔性连接与车体之间的附件点,<math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>1</mn>
  </msup>
</semantics></math> - 轴<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>1</mn>
    </msup>
  </mrow>
</semantics></math>是未脱落的梁的中轴. 第三,固定在链路最外端的尖端负载被简化为质量<math display="inline"><semantics>
  <msub>
    <mi>m</mi>
    <mi>t</mi>
  </msub>
</semantics></math>和惯性瞬间<math display="inline"><semantics>
  <msub>
    <mi>J</mi>
    <mi>t</mi>
  </msub>
</semantics></math>的点. 尖端负载随连接而发生振动,并有移位<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>w</mi>
      <mi>t</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>和相应的角<math display="inline"><semantics>
  <mrow>
    <msubsup>
      <mi>w</mi>
      <mi>t</mi>
      <mo>′</mo>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>. 灵活系统的模型可以通过以下PDE来描述:

<math display="block"><semantics>
  <mrow>
    <mo fence="true" stretchy="true">{</mo><mtable displaystyle="true">
      <mtr>
        <mtd columnalign="right">
          <mrow>
            <mover accent="true">
              <mi>w</mi>
              <mo>¨</mo>
            </mover>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mi>β</mi>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <mrow>
                  <mi>ρ</mi>
                  <mi>A</mi>
                </mrow>
              </mfrac>
            </mstyle>
            <msup>
              <mi>w</mi>
              <mrow>
                <mo>″</mo>
                <mo>″</mo>
              </mrow>
            </msup>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <mrow>
                  <mi>ρ</mi>
                  <mi>A</mi>
                </mrow>
              </mfrac>
            </mstyle>
            <msup>
              <mi>w</mi>
              <mrow>
                <mo>″</mo>
                <mo>″</mo>
              </mrow>
            </msup>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
        <mtd columnalign="left">
          <mrow>
            <mo>=</mo>
            <mi>a</mi>
            <mo>(</mo>
            <mi>t</mi>
            <mo>)</mo>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="right">
          <mrow>
            <msub>
              <mover accent="true">
                <mi>w</mi>
                <mo>¨</mo>
              </mover>
              <mi>t</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>−</mo>
            <mi>β</mi>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>m</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mrow>
                <mover accent="true">
                  <mi>w</mi>
                  <mo>˙</mo>
                </mover>
              </mrow>
              <mi>t</mi>
              <mo>‴</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>−</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>m</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mi>w</mi>
              <mi>t</mi>
              <mo>‴</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
        <mtd columnalign="left">
          <mrow>
            <mo>=</mo>
            <mi>a</mi>
            <mo>(</mo>
            <mi>t</mi>
            <mo>)</mo>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="right">
          <mrow>
            <msubsup>
              <mover accent="true">
                <mi>w</mi>
                <mo>¨</mo>
              </mover>
              <mi>t</mi>
              <mo>′</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mi>β</mi>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>J</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mover accent="true">
                <mi>w</mi>
                <mo>˙</mo>
              </mover>
              <mi>t</mi>
              <mo>″</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>J</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mi>w</mi>
              <mi>t</mi>
              <mo>″</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
        <mtd columnalign="left">
          <mrow>
            <mo>=</mo>
            <mn>0</mn>
          </mrow>
        </mtd>
      </mtr>
    </mtable>
  </mrow>
</semantics></math><span class="eq-number">(1)</span>

具有下列边界条件:

<math display="block"><semantics>
  <mrow>
    <mo fence="true" stretchy="true">{</mo><mtable>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>w</mi>
              <mi>c</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <mn>0</mn>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msubsup>
              <mi>w</mi>
              <mi>c</mi>
              <mo>′</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <mn>0</mn>
          </mrow>
        </mtd>
      </mtr>
    </mtable>
  </mrow>
</semantics></math><span class="eq-number">(2)</span>

其中<math display="inline"><semantics>
  <mi>β</mi>
</semantics></math>为拦坝因子,<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>为推车的加速度. 在这个提法中,我们将<math display="inline"><semantics>
  <mrow>
    <mover accent="true">
      <mrow>
        <mo>(</mo>
        <mo>·</mo>
        <mo>)</mo>
      </mrow>
      <mo>˙</mo>
    </mover>
    <mo>=</mo>
    <mstyle scriptlevel="0" displaystyle="true">
      <mfrac>
        <mo>∂</mo>
        <mrow>
          <mo>∂</mo>
          <mi>t</mi>
        </mrow>
      </mfrac>
    </mstyle>
  </mrow>
</semantics></math>定义为时间t的衍生物,将<math display="inline"><semantics>
  <mrow>
    <msup>
      <mrow>
        <mo>(</mo>
        <mo>·</mo>
        <mo>)</mo>
      </mrow>
      <mo>′</mo>
    </msup>
    <mo>=</mo>
    <mstyle scriptlevel="0" displaystyle="true">
      <mfrac>
        <mo>∂</mo>
        <mrow>
          <mo>∂</mo>
          <mi>x</mi>
        </mrow>
      </mfrac>
    </mstyle>
  </mrow>
</semantics></math>定义为位置x的衍生物. 有下标c的变量表示<math display="inline"><semantics>
  <mrow>
    <mi>x</mi>
    <mo>=</mo>
    <mn>0</mn>
  </mrow>
</semantics></math>(例如<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>w</mi>
      <mi>c</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <mi>w</mi>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>=</mo>
      <mn>0</mn>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>),有下标t的变量表示<math display="inline"><semantics>
  <mrow>
    <mi>x</mi>
    <mo>=</mo>
    <mi>l</mi>
  </mrow>
</semantics></math>(例如<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>w</mi>
      <mi>t</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <mi>w</mi>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>=</mo>
      <mi>l</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>). 对于模型(1),我们可以定义线性硬度操作员<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">K</mi>
      <mi>f</mi>
    </msub>
    <mo>=</mo>
    <msup>
      <mrow>
        <mo fence="true" stretchy="true">[</mo><mtable>
          <mtr>
            <mtd>
              <mstyle scriptlevel="0" displaystyle="true">
                <mfrac>
                  <mrow>
                    <mi>E</mi>
                    <mi>I</mi>
                  </mrow>
                  <mrow>
                    <mi>ρ</mi>
                    <mi>A</mi>
                  </mrow>
                </mfrac>
              </mstyle>
            </mtd>
            <mtd>
              <mrow>
                <mo>−</mo>
                <mstyle scriptlevel="0" displaystyle="true">
                  <mfrac>
                    <mrow>
                      <mi>E</mi>
                      <mi>I</mi>
                    </mrow>
                    <msub>
                      <mi>m</mi>
                      <mi>t</mi>
                    </msub>
                  </mfrac>
                </mstyle>
              </mrow>
            </mtd>
            <mtd>
              <mstyle scriptlevel="0" displaystyle="true">
                <mfrac>
                  <mrow>
                    <mi>E</mi>
                    <mi>I</mi>
                  </mrow>
                  <msub>
                    <mi>J</mi>
                    <mi>t</mi>
                  </msub>
                </mfrac>
              </mstyle>
            </mtd>
          </mtr>
        </mtable>
      <mo fence="true" stretchy="true">]</mo></mrow>
      <mi>T</mi>
    </msup>
  </mrow>
</semantics></math>和线性坝体操作员<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">D</mi>
      <mi>f</mi>
    </msub>
    <mo>=</mo>
    <mi>β</mi>
    <msub>
      <mi mathvariant="script">K</mi>
      <mi>f</mi>
    </msub>
  </mrow>
</semantics></math>,它们分别代表了硬度和坝体对系统偏移的影响. 这些操作员确保了灵活系统的动态行为得到准确的捕捉.

<img src="assets/figures/fig-01-1.jpg" loading="lazy" alt="图 1">

图 1. 系统模型。

具体来说,运动规划问题在于为特定翻译运动任务设置推车的加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,同时尽可能抑制连接的偏转<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>. 我们将提出一种基于PINN的输入成形方法,以便在下一节中解决这个问题。

## 3. 基于 PINN 的输入整形方法

图2说明了基于PINN的输入整形技术的框架。 神经网络被构建成 近似振动偏移, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>  . 输入整形器用于通过一组可训练的冲动产生加速度的运动曲线<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>. 网络参数和冲动按照基于系统物理模型的损耗函数以及振动的模式系数来训练. 通过这种方式,寻求最佳网络参数和冲动来抑制振动,同时满足物理限制. 为了有效学习,采用了分两个阶段的培训战略。 该方法的细节介绍如下.

<img src="assets/figures/fig-02-1.jpg" loading="lazy" alt="图 2">

图 2. 所提 PINN 输入整形方法的框架。

### 3.1. PINN 结构

我们用PINN作为行动规划问题的网络解答器. 这个PINN解析器中使用的神经网络是一个完全连接的神经网络,<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>w</mi>
      <mi>NN</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>;</mo>
      <msub>
        <mi>θ</mi>
        <mi>w</mi>
      </msub>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,将位置x和时间t作为输入和返回<math display="inline"><semantics>
  <mrow>
    <mover accent="true">
      <mi>w</mi>
      <mo>^</mo>
    </mover>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>作为<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>的近似值如下:

<math display="block"><semantics>
  <mtable displaystyle="true">
    <mtr>
      <mtd columnalign="right">
        <mrow>
          <mi>input</mi>
          <mspace width="4.pt"></mspace>
          <mrow>
            <mi>layer</mi>
            <mo>:</mo>
          </mrow>
        </mrow>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mspace width="4pt"></mspace>
          <mspace width="4pt"></mspace>
          <msup>
            <mi mathvariant="script">N</mi>
            <mn>0</mn>
          </msup>
          <mo>=</mo>
          <mrow>
            <mo>(</mo>
            <mi>x</mi>
            <mo>,</mo>
            <mi>t</mi>
            <mo>)</mo>
          </mrow>
          <mo>∈</mo>
          <msup>
            <mo>ℜ</mo>
            <mn>2</mn>
          </msup>
        </mrow>
      </mtd>
    </mtr>
    <mtr>
      <mtd columnalign="right">
        <mrow>
          <mi>hidden</mi>
          <mspace width="4.pt"></mspace>
          <mrow>
            <mi>layers</mi>
            <mo>:</mo>
          </mrow>
        </mrow>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mspace width="4pt"></mspace>
          <mspace width="4pt"></mspace>
          <msup>
            <mi mathvariant="script">N</mi>
            <mi>m</mi>
          </msup>
          <mo>=</mo>
          <mi>σ</mi>
          <mrow>
            <mo>(</mo>
            <msup>
              <mi>W</mi>
              <mi>m</mi>
            </msup>
            <msup>
              <mi mathvariant="script">N</mi>
              <mrow>
                <mi>m</mi>
                <mo>−</mo>
                <mn>1</mn>
              </mrow>
            </msup>
            <mo>+</mo>
            <msup>
              <mi>b</mi>
              <mi>m</mi>
            </msup>
            <mo>)</mo>
          </mrow>
          <mo>∈</mo>
          <msup>
            <mo>ℜ</mo>
            <msub>
              <mi>N</mi>
              <mi>m</mi>
            </msub>
          </msup>
          <mo>,</mo>
        </mrow>
      </mtd>
    </mtr>
    <mtr>
      <mtd columnalign="right">
        <mspace width="1.em"></mspace>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mspace width="4pt"></mspace>
          <mspace width="4pt"></mspace>
          <mi>for</mi>
          <mspace width="4.pt"></mspace>
          <mn>1</mn>
          <mo>≤</mo>
          <mi>m</mi>
          <mo>≤</mo>
          <mi>M</mi>
          <mo>−</mo>
          <mn>1</mn>
        </mrow>
      </mtd>
    </mtr>
    <mtr>
      <mtd columnalign="right">
        <mrow>
          <mi>output</mi>
          <mspace width="4.pt"></mspace>
          <mrow>
            <mi>layer</mi>
            <mo>:</mo>
          </mrow>
        </mrow>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mspace width="4pt"></mspace>
          <mspace width="4pt"></mspace>
          <msub>
            <mi>w</mi>
            <mi>NN</mi>
          </msub>
          <mo>=</mo>
          <msup>
            <mi>W</mi>
            <mi>M</mi>
          </msup>
          <msup>
            <mi mathvariant="script">N</mi>
            <mrow>
              <mi>M</mi>
              <mo>−</mo>
              <mn>1</mn>
            </mrow>
          </msup>
          <mo>+</mo>
          <msup>
            <mi>b</mi>
            <mi>M</mi>
          </msup>
          <mo>∈</mo>
          <mo>ℜ</mo>
        </mrow>
      </mtd>
    </mtr>
  </mtable>
</semantics></math><span class="eq-number">(3)</span>

其中<math display="inline"><semantics>
  <msup>
    <mi mathvariant="script">N</mi>
    <mn>0</mn>
  </msup>
</semantics></math>为网络输入,<math display="inline"><semantics>
  <msup>
    <mi mathvariant="script">N</mi>
    <mi>m</mi>
  </msup>
</semantics></math>为m-th层输出,<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>为网络输出. <math display="inline"><semantics>
  <mi>σ</mi>
</semantics></math>是一个给定的非线性激活函数. <math display="inline"><semantics>
  <msup>
    <mi>W</mi>
    <mi>m</mi>
  </msup>
</semantics></math>和<math display="inline"><semantics>
  <msup>
    <mi>b</mi>
    <mi>m</mi>
  </msup>
</semantics></math>表示为m-th层的重量矩阵和偏差矢量. 这些参数被重排为参数矢量<math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math>. 这个设计中的网络输入是空间坐标x和时间坐标t的交集,形成二维矢量. 此矢量通过隐藏层处理,并传递到输出层以产生最终的scalar输出<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>,这代表了偏移<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>的估计.

神经网络的损耗功能<math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math>,应当在满足物理模型限制的同时,对振动抑制的性能进行衡算. 它是两个指数的加权总和:

<math display="block"><semantics>
  <mrow>
    <mi mathvariant="script">L</mi>
    <mo>=</mo>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>PINN</mi>
    </msub>
    <mo>+</mo>
    <mi>λ</mi>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>vs</mi>
    </msub>
  </mrow>
</semantics></math><span class="eq-number">(4)</span>

其中<math display="inline"><semantics>
  <mi>λ</mi>
</semantics></math>为权重术语. 该指数<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>vs</mi>
  </msub>
</semantics></math>评价振动压制的性能. 它是偏移<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>的一个功能,将在本节C部分中拟订。 指数<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PINN</mi>
  </msub>
</semantics></math>主要包含PDE模型限制. 具体而言,它包括内部损失<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PDE</mi>
  </msub>
</semantics></math>和边界条件损失<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>BC</mi>
  </msub>
</semantics></math>。

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>PINN</mi>
    </msub>
    <mo>=</mo>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>PDE</mi>
    </msub>
    <mo>+</mo>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>BC</mi>
    </msub>
    <mo>.</mo>
  </mrow>
</semantics></math><span class="eq-number">(5)</span>

<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PDE</mi>
  </msub>
</semantics></math>是方程式(1)中给出的PDE的残基总和,使用同位点的近似状态<math display="inline"><semantics>
  <mrow>
    <mover accent="true">
      <mi>w</mi>
      <mo>^</mo>
    </mover>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>计算.

<math display="block"><semantics>
  <mtable displaystyle="true">
    <mtr>
      <mtd columnalign="right">
        <msub>
          <mi mathvariant="script">L</mi>
          <mi>PDE</mi>
        </msub>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mo>=</mo>
          <mstyle scriptlevel="0" displaystyle="true">
            <mfrac>
              <mn>1</mn>
              <msub>
                <mi>N</mi>
                <mi>r</mi>
              </msub>
            </mfrac>
          </mstyle>
          <munderover>
            <mo>∑</mo>
            <mrow>
              <mi>i</mi>
              <mo>=</mo>
              <mn>1</mn>
            </mrow>
            <msub>
              <mi>N</mi>
              <mi>r</mi>
            </msub>
          </munderover>
          <mrow>
            <mo>|</mo>
            <mo>|</mo>
          </mrow>
          <msub>
            <mi>R</mi>
            <mn>1</mn>
          </msub>
          <mrow>
            <mo>(</mo>
            <msub>
              <mi>x</mi>
              <mi>i</mi>
            </msub>
            <mo>,</mo>
            <msub>
              <mi>t</mi>
              <mi>i</mi>
            </msub>
            <mo>)</mo>
          </mrow>
          <msup>
            <mrow>
              <mo>|</mo>
              <mo>|</mo>
            </mrow>
            <mn>2</mn>
          </msup>
          <mo>+</mo>
          <mstyle scriptlevel="0" displaystyle="true">
            <mfrac>
              <mn>1</mn>
              <msub>
                <mi>N</mi>
                <mi>t</mi>
              </msub>
            </mfrac>
          </mstyle>
          <munderover>
            <mo>∑</mo>
            <mrow>
              <mi>i</mi>
              <mo>=</mo>
              <mn>1</mn>
            </mrow>
            <msub>
              <mi>N</mi>
              <mi>t</mi>
            </msub>
          </munderover>
          <mrow>
            <mo fence="true" stretchy="true">(</mo><mrow>
              <mo>|</mo>
              <mo>|</mo>
            </mrow>
            <msub>
              <mi>R</mi>
              <mn>2</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <msub>
                <mi>x</mi>
                <mi>i</mi>
              </msub>
              <mo>,</mo>
              <msub>
                <mi>t</mi>
                <mi>i</mi>
              </msub>
              <mo>)</mo>
            </mrow>
            <msup>
              <mrow>
                <mo>|</mo>
                <mo>|</mo>
              </mrow>
              <mn>2</mn>
            </msup>
            <mo>+</mo>
            <mrow>
              <mo>|</mo>
              <mo>|</mo>
            </mrow>
            <msub>
              <mi>R</mi>
              <mn>3</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <msub>
                <mi>x</mi>
                <mi>i</mi>
              </msub>
              <mo>,</mo>
              <msub>
                <mi>t</mi>
                <mi>i</mi>
              </msub>
              <mo>)</mo>
            </mrow>
            <msup>
              <mrow>
                <mo>|</mo>
                <mo>|</mo>
              </mrow>
              <mn>2</mn>
            </msup>
          <mo fence="true" stretchy="true">)</mo></mrow>
          <mo>,</mo>
        </mrow>
      </mtd>
    </mtr>
  </mtable>
</semantics></math><span class="eq-number">(6)</span>

地点

<math display="block"><semantics>
  <mrow>
    <mo fence="true" stretchy="true">{</mo><mtable>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>R</mi>
              <mn>1</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <mover accent="true">
              <mover accent="true">
                <mi>w</mi>
                <mo>^</mo>
              </mover>
              <mo>¨</mo>
            </mover>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mi>β</mi>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <mrow>
                  <mi>ρ</mi>
                  <mi>A</mi>
                </mrow>
              </mfrac>
            </mstyle>
            <msup>
              <mover accent="true">
                <mover accent="true">
                  <mi>w</mi>
                  <mo>^</mo>
                </mover>
                <mo>˙</mo>
              </mover>
              <mrow>
                <mo>″</mo>
                <mo>″</mo>
              </mrow>
            </msup>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <mrow>
                  <mi>ρ</mi>
                  <mi>A</mi>
                </mrow>
              </mfrac>
            </mstyle>
            <msup>
              <mover accent="true">
                <mi>w</mi>
                <mo>^</mo>
              </mover>
              <mrow>
                <mo>″</mo>
                <mo>″</mo>
              </mrow>
            </msup>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>−</mo>
            <mi>a</mi>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>,</mo>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>R</mi>
              <mn>2</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <msub>
              <mover accent="true">
                <mover accent="true">
                  <mi>w</mi>
                  <mo>^</mo>
                </mover>
                <mo>¨</mo>
              </mover>
              <mi>t</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>−</mo>
            <mi>β</mi>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>m</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mover accent="true">
                <mover accent="true">
                  <mi>w</mi>
                  <mo>^</mo>
                </mover>
                <mo>˙</mo>
              </mover>
              <mi>t</mi>
              <mo>‴</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>−</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>m</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mover accent="true">
                <mi>w</mi>
                <mo>^</mo>
              </mover>
              <mi>t</mi>
              <mo>‴</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>−</mo>
            <mi>a</mi>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>,</mo>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>R</mi>
              <mn>3</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <msubsup>
              <mover accent="true">
                <mover accent="true">
                  <mi>w</mi>
                  <mo>^</mo>
                </mover>
                <mo>¨</mo>
              </mover>
              <mi>t</mi>
              <mo>′</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mi>β</mi>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>J</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mover accent="true">
                <mover accent="true">
                  <mi>w</mi>
                  <mo>^</mo>
                </mover>
                <mo>˙</mo>
              </mover>
              <mi>t</mi>
              <mo>″</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>+</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>J</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mover accent="true">
                <mi>w</mi>
                <mo>^</mo>
              </mover>
              <mi>t</mi>
              <mo>″</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>.</mo>
          </mrow>
        </mtd>
      </mtr>
    </mtable>
  </mrow>
</semantics></math><span class="eq-number">(7)</span>

边界条件损失还包括两部分:方程式(2)中给出的两个边界限制在同位点上的剩余部分.

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>BC</mi>
    </msub>
    <mo>=</mo>
    <mstyle scriptlevel="0" displaystyle="true">
      <mfrac>
        <mn>1</mn>
        <msub>
          <mi>N</mi>
          <mi>b</mi>
        </msub>
      </mfrac>
    </mstyle>
    <munderover>
      <mo>∑</mo>
      <mrow>
        <mi>j</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <msub>
        <mi>N</mi>
        <mi>b</mi>
      </msub>
    </munderover>
    <mrow>
      <mo fence="true" stretchy="true">(</mo><msub>
        <mi>B</mi>
        <mn>1</mn>
      </msub>
      <msup>
        <mrow>
          <mo>(</mo>
          <msub>
            <mi>x</mi>
            <mi>j</mi>
          </msub>
          <mo>,</mo>
          <msub>
            <mi>t</mi>
            <mi>j</mi>
          </msub>
          <mo>)</mo>
        </mrow>
        <mn>2</mn>
      </msup>
      <mo>+</mo>
      <msub>
        <mi>B</mi>
        <mn>2</mn>
      </msub>
      <msup>
        <mrow>
          <mo>(</mo>
          <msub>
            <mi>x</mi>
            <mi>j</mi>
          </msub>
          <mo>,</mo>
          <msub>
            <mi>t</mi>
            <mi>j</mi>
          </msub>
          <mo>)</mo>
        </mrow>
        <mn>2</mn>
      </msup>
    <mo fence="true" stretchy="true">)</mo></mrow>
    <mo>.</mo>
  </mrow>
</semantics></math><span class="eq-number">(8)</span>

地点

<math display="block"><semantics>
  <mrow>
    <mo fence="true" stretchy="true">{</mo><mtable>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>B</mi>
              <mn>1</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <msub>
              <mover accent="true">
                <mi>w</mi>
                <mo>^</mo>
              </mover>
              <mi>c</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>,</mo>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>B</mi>
              <mn>2</mn>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>,</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <msubsup>
              <mover accent="true">
                <mi>w</mi>
                <mo>^</mo>
              </mover>
              <mi>c</mi>
              <mo>′</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>t</mi>
              <mo>)</mo>
            </mrow>
            <mo>.</mo>
          </mrow>
        </mtd>
      </mtr>
    </mtable>
  </mrow>
</semantics></math><span class="eq-number">(9)</span>

合位点统一分布在spatiotemporal域<math display="inline"><semantics>
  <mrow>
    <mo>[</mo>
    <mn>0</mn>
    <mo>,</mo>
    <mi>l</mi>
    <mo>]</mo>
    <mo>×</mo>
    <mo>[</mo>
    <mn>0</mn>
    <mo>,</mo>
    <mi>T</mi>
    <mo>]</mo>
  </mrow>
</semantics></math>,其中T表示操作的终端时间. 在培训阶段,<math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>r</mi>
  </msub>
</semantics></math>和<math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>t</mi>
  </msub>
</semantics></math>代表用于评价PDEs残存物的同位点数目,而<math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>b</mi>
  </msub>
</semantics></math>则代表用于强制执行边界条件的同位点数目。 第<math display="inline"><semantics>
  <msubsup>
    <mrow>
      <mo>{</mo>
      <msub>
        <mi>x</mi>
        <mi>i</mi>
      </msub>
      <mo>,</mo>
      <msub>
        <mi>t</mi>
        <mi>i</mi>
      </msub>
      <mo>}</mo>
    </mrow>
    <mrow>
      <mi>i</mi>
      <mo>=</mo>
      <mn>1</mn>
    </mrow>
    <msub>
      <mi>N</mi>
      <mi>r</mi>
    </msub>
  </msubsup>
</semantics></math>、<math display="inline"><semantics>
  <msubsup>
    <mrow>
      <mo>{</mo>
      <msub>
        <mi>x</mi>
        <mi>i</mi>
      </msub>
      <mo>,</mo>
      <msub>
        <mi>t</mi>
        <mi>i</mi>
      </msub>
      <mo>}</mo>
    </mrow>
    <mrow>
      <mi>i</mi>
      <mo>=</mo>
      <mn>1</mn>
    </mrow>
    <msub>
      <mi>N</mi>
      <mi>t</mi>
    </msub>
  </msubsup>
</semantics></math>和<math display="inline"><semantics>
  <msubsup>
    <mrow>
      <mo>{</mo>
      <msub>
        <mi>x</mi>
        <mi>j</mi>
      </msub>
      <mo>,</mo>
      <msub>
        <mi>t</mi>
        <mi>j</mi>
      </msub>
      <mo>}</mo>
    </mrow>
    <mrow>
      <mi>i</mi>
      <mo>=</mo>
      <mn>1</mn>
    </mrow>
    <msub>
      <mi>N</mi>
      <mi>b</mi>
    </msub>
  </msubsup>
</semantics></math>套分别代表了方程式(1)给出的PDE的训练点和方程式(2)给出的边界条件。

在PINN解析器中,网络参数<math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math>和加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>是培训阶段通过尽量减少损失函数<math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math>而必须学习的未知变量.

<math display="block"><semantics>
  <mrow>
    <mrow>
      <mo>(</mo>
      <msubsup>
        <mi>θ</mi>
        <mi>w</mi>
        <mo>*</mo>
      </msubsup>
      <mo>,</mo>
      <msup>
        <mi>a</mi>
        <mo>*</mo>
      </msup>
      <mrow>
        <mo>(</mo>
        <mi>t</mi>
        <mo>)</mo>
      </mrow>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <munder>
      <mrow>
        <mo form="prefix">arg</mo>
        <mo movablelimits="true" form="prefix">min</mo>
      </mrow>
      <mrow>
        <msub>
          <mi>θ</mi>
          <mi>w</mi>
        </msub>
        <mo>,</mo>
        <mi>a</mi>
        <mrow>
          <mo>(</mo>
          <mi>t</mi>
          <mo>)</mo>
        </mrow>
      </mrow>
    </munder>
    <mi mathvariant="script">L</mi>
    <mo>.</mo>
  </mrow>
</semantics></math><span class="eq-number">(10)</span>

然而,这并不容易解决,因为未知的加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>是时间的连续函数. 传统的梯度下降法不能直接用于在这个无限维的设定中找到最小值. 为了实现可行的优化,我们在下一部分引入输入-形状技术来简化问题.

### 3.2. 输入整形技术

输入-形状技术背后的主要思想是利用命令冲动的顺序,通过微调给定的运动来规划物体的运动. 在输入-形状技术中,运动一般不需要预先指定. 输入冲动可以独立于特定的运动来设计. 然而,这种方法只对简单的运动任务有效. 当运动功能变得复杂时,特别是具有高度非线性时,系统动态会受到很大影响. 在这种情况下,预先说明动议并将其纳入设计过程是实现最佳业绩的更好战略。 因此,在我们的设计中,我们预先确定了动议。 在我们的灵活系统中,推车的加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,是由连接一个预先设定的加速度剖面<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>a</mi>
      <mn>0</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,并带有命令信号<math display="inline"><semantics>
  <mrow>
    <mi>u</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>决定的.

<math display="block"><semantics>
  <mrow>
    <mi>a</mi>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <mrow>
      <mo>(</mo>
      <mi>u</mi>
      <mo>∗</mo>
      <msub>
        <mi>a</mi>
        <mn>0</mn>
      </msub>
      <mo>)</mo>
    </mrow>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <msubsup>
      <mo>∫</mo>
      <mrow>
        <mo>−</mo>
        <mo>∞</mo>
      </mrow>
      <mo>∞</mo>
    </msubsup>
    <mi>u</mi>
    <mrow>
      <mo>(</mo>
      <mi>τ</mi>
      <mo>)</mo>
    </mrow>
    <msub>
      <mi>a</mi>
      <mn>0</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>−</mo>
      <mi>τ</mi>
      <mo>)</mo>
    </mrow>
    <mspace width="0.166667em"></mspace>
    <mi>d</mi>
    <mi>τ</mi>
    <mo>,</mo>
  </mrow>
</semantics></math><span class="eq-number">(11)</span>

指令信号<math display="inline"><semantics>
  <mrow>
    <mi>u</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,其特征是脉冲序列<math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">u</mi>
    <mo>=</mo>
    <mrow>
      <mo fence="true" stretchy="true">[</mo><mi mathvariant="bold-italic">A</mi>
      <mo>,</mo>
      <mi mathvariant="bold-italic">τ</mi>
    <mo fence="true" stretchy="true">]</mo></mrow>
  </mrow>
</semantics></math>,其中<math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">A</mi>
    <mo>=</mo>
    <mo>(</mo>
    <msub>
      <mi>A</mi>
      <mn>1</mn>
    </msub>
    <mo>,</mo>
    <msub>
      <mi>A</mi>
      <mn>2</mn>
    </msub>
    <mo>,</mo>
    <mo>…</mo>
    <mo>,</mo>
    <msub>
      <mi>A</mi>
      <mi>n</mi>
    </msub>
    <mo>)</mo>
  </mrow>
</semantics></math>代表特定脉冲振动的矢量,<math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">τ</mi>
    <mo>=</mo>
    <mo>(</mo>
    <msub>
      <mi>τ</mi>
      <mn>1</mn>
    </msub>
    <mo>,</mo>
    <msub>
      <mi>τ</mi>
      <mn>2</mn>
    </msub>
    <mo>,</mo>
    <mo>…</mo>
    <mo>,</mo>
    <msub>
      <mi>τ</mi>
      <mi>n</mi>
    </msub>
    <mo>)</mo>
  </mrow>
</semantics></math>代表与这些脉冲对应的延迟间隔的矢量. 冲动的顺序<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>被选择,以确保每个冲动产生的累积残余振动相互抵消,从而产生一个参考运动,略偏离初始运动,但不产生系统中的残余振动.

在常规输入指令-形状技术中,计算指令序列<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>,需要了解系统的固有频率<math display="inline"><semantics>
  <msub>
    <mi>ω</mi>
    <mi>n</mi>
  </msub>
</semantics></math>,以及坝比<math display="inline"><semantics>
  <mi>ζ</mi>
</semantics></math>. 例如,常见的输入整形器,如零振动(ZV)形状器和零振动衍生器(ZVD)形状器,可能使用系统第一个模式的频率作为<math display="inline"><semantics>
  <msub>
    <mi>ω</mi>
    <mi>n</mi>
  </msub>
</semantics></math>来计算冲动序列如下: 1.

### 3.2.1. 零振动（ZV）整形器

<math display="block">
              <semantics>
                <mtable displaystyle="true">
                  <mtr>
                    <mtd columnalign="right">
                      <mrow>
                        <mo fence="true" stretchy="true">{</mo><mtable>
                          <mtr>
                            <mtd columnalign="left">
                              <msub>
                                <mi>A</mi>
                                <mn>1</mn>
                              </msub>
                            </mtd>
                            <mtd columnalign="left">
                              <mrow>
                                <mo>=</mo>
                                <mstyle scriptlevel="0" displaystyle="true">
                                  <mfrac>
                                    <mn>1</mn>
                                    <mrow>
                                      <mn>1</mn>
                                      <mo>+</mo>
                                      <mi>K</mi>
                                    </mrow>
                                  </mfrac>
                                </mstyle>
                                <mo>,</mo>
                                <mspace width="1.em"></mspace>
                                <msub>
                                  <mi>τ</mi>
                                  <mn>1</mn>
                                </msub>
                                <mo>=</mo>
                                <mn>0</mn>
                                <mo>,</mo>
                              </mrow>
                            </mtd>
                          </mtr>
                          <mtr>
                            <mtd columnalign="left">
                              <msub>
                                <mi>A</mi>
                                <mn>2</mn>
                              </msub>
                            </mtd>
                            <mtd columnalign="left">
                              <mrow>
                                <mo>=</mo>
                                <mstyle scriptlevel="0" displaystyle="true">
                                  <mfrac>
                                    <mi>K</mi>
                                    <mrow>
                                      <mn>1</mn>
                                      <mo>+</mo>
                                      <mi>K</mi>
                                    </mrow>
                                  </mfrac>
                                </mstyle>
                                <mo>,</mo>
                                <mspace width="1.em"></mspace>
                                <msub>
                                  <mi>τ</mi>
                                  <mn>2</mn>
                                </msub>
                                <mo>=</mo>
                                <mi>T</mi>
                              </mrow>
                            </mtd>
                          </mtr>
                        </mtable>
                      </mrow>
                    </mtd>
                  </mtr>
                </mtable>
              </semantics>
            </math><span class="eq-number">(12)</span>

### 3.2.2. 零振动及其导数（ZVD）整形器

<math display="block"><semantics>
  <mtable displaystyle="true">
    <mtr>
      <mtd columnalign="right">
        <mrow>
          <mo fence="true" stretchy="true">{</mo><mtable>
            <mtr>
              <mtd columnalign="left">
                <msub>
                  <mi>A</mi>
                  <mn>1</mn>
                </msub>
              </mtd>
              <mtd columnalign="left">
                <mrow>
                  <mo>=</mo>
                  <mstyle scriptlevel="0" displaystyle="true">
                    <mfrac>
                      <mn>1</mn>
                      <mrow>
                        <mn>1</mn>
                        <mo>+</mo>
                        <mn>2</mn>
                        <mi>K</mi>
                        <mo>+</mo>
                        <msup>
                          <mi>K</mi>
                          <mn>2</mn>
                        </msup>
                      </mrow>
                    </mfrac>
                  </mstyle>
                  <mo>,</mo>
                  <mspace width="1.em"></mspace>
                  <msub>
                    <mi>τ</mi>
                    <mn>1</mn>
                  </msub>
                  <mo>=</mo>
                  <mn>0</mn>
                  <mo>,</mo>
                </mrow>
              </mtd>
            </mtr>
            <mtr>
              <mtd columnalign="left">
                <msub>
                  <mi>A</mi>
                  <mn>2</mn>
                </msub>
              </mtd>
              <mtd columnalign="left">
                <mrow>
                  <mo>=</mo>
                  <mstyle scriptlevel="0" displaystyle="true">
                    <mfrac>
                      <mrow>
                        <mn>2</mn>
                        <mi>K</mi>
                      </mrow>
                      <mrow>
                        <mn>1</mn>
                        <mo>+</mo>
                        <mn>2</mn>
                        <mi>K</mi>
                        <mo>+</mo>
                        <msup>
                          <mi>K</mi>
                          <mn>2</mn>
                        </msup>
                      </mrow>
                    </mfrac>
                  </mstyle>
                  <mo>,</mo>
                  <mspace width="1.em"></mspace>
                  <msub>
                    <mi>τ</mi>
                    <mn>2</mn>
                  </msub>
                  <mo>=</mo>
                  <mi>T</mi>
                  <mo>,</mo>
                </mrow>
              </mtd>
            </mtr>
            <mtr>
              <mtd columnalign="left">
                <msub>
                  <mi>A</mi>
                  <mn>3</mn>
                </msub>
              </mtd>
              <mtd columnalign="left">
                <mrow>
                  <mo>=</mo>
                  <mstyle scriptlevel="0" displaystyle="true">
                    <mfrac>
                      <msup>
                        <mi>K</mi>
                        <mn>2</mn>
                      </msup>
                      <mrow>
                        <mn>1</mn>
                        <mo>+</mo>
                        <mn>2</mn>
                        <mi>K</mi>
                        <mo>+</mo>
                        <msup>
                          <mi>K</mi>
                          <mn>2</mn>
                        </msup>
                      </mrow>
                    </mfrac>
                  </mstyle>
                  <mo>,</mo>
                  <mspace width="1.em"></mspace>
                  <msub>
                    <mi>τ</mi>
                    <mn>3</mn>
                  </msub>
                  <mo>=</mo>
                  <mn>2</mn>
                  <mi>T</mi>
                </mrow>
              </mtd>
            </mtr>
          </mtable>
        </mrow>
      </mtd>
    </mtr>
  </mtable>
</semantics></math><span class="eq-number">(13)</span>

<math display="inline"><semantics>
  <mrow>
    <mi>K</mi>
    <mo>=</mo>
    <msup>
      <mi>e</mi>
      <mstyle scriptlevel="0" displaystyle="true">
        <mfrac>
          <mi>π</mi>
          <msqrt>
            <mrow>
              <mn>1</mn>
              <mo>−</mo>
              <msup>
                <mi>ζ</mi>
                <mn>2</mn>
              </msup>
            </mrow>
          </msqrt>
        </mfrac>
      </mstyle>
    </msup>
  </mrow>
</semantics></math> 和<math display="inline"><semantics>
  <mrow>
    <mi>T</mi>
    <mo>=</mo>
    <mstyle scriptlevel="0" displaystyle="true">
      <mfrac>
        <mi>π</mi>
        <mrow>
          <msub>
            <mi>ω</mi>
            <mi>n</mi>
          </msub>
          <msqrt>
            <mrow>
              <mn>1</mn>
              <mo>−</mo>
              <msup>
                <mi>ζ</mi>
                <mn>2</mn>
              </msup>
            </mrow>
          </msqrt>
        </mrow>
      </mfrac>
    </mstyle>
  </mrow>
</semantics></math>。

然而,就多模式系统而言,由于需要满足多种制约条件[14],得出一般分析解决办法变得具有挑战性。

计算负担可以转移到上文提议的PINN框架. 形状加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,由一个未知的冲动指令定义<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>,被注入网络. 未知的冲动指令<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>,被建模为PINN框架内的一组可学习参数. 由于这是一个有限维向量,因此有可能使用传统的梯度下降法来寻找最佳的向量。

### 3.3. 基于模态的损失函数

损失功能设计<math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math>,基于偏移<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,可以显著影响网络训练的速度和结果. 特别是对于振动偏移<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,设计损失功能变得更具挑战性,因为它是一个在瞬间域上定义的连续函数. 要设计直接从连续函数中提取信息的函数,可以使用函数的绝对或四极调控区域. 此外,还可以使用该功能的最大振幅。 然而,为了设计一个能更好地支持网络学习的功能,我们利用模式信息作为其构建的基础。 通过使用模式分析来降低复杂性,这种方法通常用于研究振动的动态行为. 模式分析方法将振动响应分解为一系列模式,利用其正交性能将复杂的振动问题简化为可管理组件. 然后,通过考虑足够数量的这些成分,我们可以提取振动的主要动态特征. 由于这种模式信息代表了系统的主要动态,它引导网络在系统的主要子空间内学习.

对于正在审议的灵活系统,偏移状态<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,可以用模式基础表示为振型的线性组合.

<math display="block"><semantics>
  <mrow>
    <mi>w</mi>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <munderover>
      <mo>∑</mo>
      <mrow>
        <mi>i</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <mo>∞</mo>
    </munderover>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math><span class="eq-number">(14)</span>

其中<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>为空间基函数,<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>为状态投影<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>为相应的基函数.

在模式分析法中,空间基础函数<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>被称为振型,被选为系统硬度操作器的精度元件. 它可以通过解决与系统PDEs相关的以下eigenvalue问题而获得:

<math display="block"><semantics>
  <mrow>
    <mo fence="true" stretchy="true">{</mo><mtable displaystyle="true">
      <mtr>
        <mtd columnalign="right">
          <mrow>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <mrow>
                  <mi>ρ</mi>
                  <mi>A</mi>
                </mrow>
              </mfrac>
            </mstyle>
            <msubsup>
              <mi>W</mi>
              <mi>i</mi>
              <mrow>
                <mo>″</mo>
                <mo>″</mo>
              </mrow>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
        <mtd columnalign="left">
          <mrow>
            <mo>=</mo>
            <msub>
              <mi>λ</mi>
              <mi>i</mi>
            </msub>
            <msub>
              <mi>W</mi>
              <mi>i</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>x</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="right">
          <mrow>
            <mo>−</mo>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>m</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mi>W</mi>
              <mi>i</mi>
              <mo>‴</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>l</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
        <mtd columnalign="left">
          <mrow>
            <mo>=</mo>
            <msub>
              <mi>λ</mi>
              <mi>i</mi>
            </msub>
            <msub>
              <mi>W</mi>
              <mi>i</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mi>l</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="right">
          <mrow>
            <mstyle scriptlevel="0" displaystyle="true">
              <mfrac>
                <mrow>
                  <mi>E</mi>
                  <mi>I</mi>
                </mrow>
                <msub>
                  <mi>J</mi>
                  <mi>t</mi>
                </msub>
              </mfrac>
            </mstyle>
            <msubsup>
              <mi>W</mi>
              <mi>i</mi>
              <mo>″</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>l</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
        <mtd columnalign="left">
          <mrow>
            <mo>=</mo>
            <msub>
              <mi>λ</mi>
              <mi>i</mi>
            </msub>
            <msubsup>
              <mi>W</mi>
              <mi>i</mi>
              <mo>′</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mi>l</mi>
              <mo>)</mo>
            </mrow>
          </mrow>
        </mtd>
      </mtr>
    </mtable>
  </mrow>
</semantics></math><span class="eq-number">(15)</span>

具有下列边界条件:

<math display="block"><semantics>
  <mrow>
    <mo fence="true" stretchy="true">{</mo><mtable>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msub>
              <mi>W</mi>
              <mi>i</mi>
            </msub>
            <mrow>
              <mo>(</mo>
              <mn>0</mn>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <mn>0</mn>
          </mrow>
        </mtd>
      </mtr>
      <mtr>
        <mtd columnalign="left">
          <mrow>
            <msubsup>
              <mi>W</mi>
              <mi>i</mi>
              <mo>′</mo>
            </msubsup>
            <mrow>
              <mo>(</mo>
              <mn>0</mn>
              <mo>)</mo>
            </mrow>
            <mo>=</mo>
            <mn>0</mn>
          </mrow>
        </mtd>
      </mtr>
    </mtable>
  </mrow>
</semantics></math><span class="eq-number">(16)</span>

其中<math display="inline"><semantics>
  <msub>
    <mi>λ</mi>
    <mi>i</mi>
  </msub>
</semantics></math>为元值. 振型的一般溶液<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,由

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <mi>A</mi>
    <mo form="prefix">cos</mo>
    <msub>
      <mi>κ</mi>
      <mi>i</mi>
    </msub>
    <mi>x</mi>
    <mo>+</mo>
    <mi>B</mi>
    <mo form="prefix">sin</mo>
    <msub>
      <mi>κ</mi>
      <mi>i</mi>
    </msub>
    <mi>x</mi>
    <mo>+</mo>
    <mi>C</mi>
    <mo form="prefix">cosh</mo>
    <msub>
      <mi>κ</mi>
      <mi>i</mi>
    </msub>
    <mi>x</mi>
    <mo>+</mo>
    <mi>D</mi>
    <mo form="prefix">sinh</mo>
    <msub>
      <mi>κ</mi>
      <mi>i</mi>
    </msub>
    <mi>x</mi>
  </mrow>
</semantics></math><span class="eq-number">(17)</span>

其中<math display="inline"><semantics>
  <mrow>
    <msubsup>
      <mi>κ</mi>
      <mi>i</mi>
      <mn>4</mn>
    </msubsup>
    <mo>=</mo>
    <mstyle scriptlevel="0" displaystyle="true">
      <mfrac>
        <mrow>
          <mi>ρ</mi>
          <mi>A</mi>
        </mrow>
        <mrow>
          <mi>E</mi>
          <mi>I</mi>
        </mrow>
      </mfrac>
    </mstyle>
    <msub>
      <mi>λ</mi>
      <mi>i</mi>
    </msub>
  </mrow>
</semantics></math>,和A,B,C,D是待定的常数.

为了解决eigenvalues <math display="inline"><semantics>
  <msub>
    <mi>λ</mi>
    <mi>i</mi>
  </msub>
</semantics></math>,一般溶液被替换成Equations(15)和(16)给出的eigenvalue问题. 这导致了一种非线性特征方程,其根是eigenvalus. 对于我们的系统来说,前面的数值<math display="inline"><semantics>
  <msub>
    <mi>λ</mi>
    <mi>i</mi>
  </msub>
</semantics></math>的数字解决方案由以下数字给出:

<math display="block"><semantics>
  <mtable displaystyle="true">
    <mtr>
      <mtd columnalign="right">
        <mrow>
          <msub>
            <mi>λ</mi>
            <mi>i</mi>
          </msub>
          <mo>=</mo>
        </mrow>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mn>0.9641</mn>
          <mo>,</mo>
          <mn>2.4175</mn>
          <mo>,</mo>
          <mn>4.0507</mn>
          <mo>,</mo>
          <mn>5.6771</mn>
          <mo>,</mo>
          <mo>…</mo>
          <mspace width="1.em"></mspace>
          <mo>(</mo>
          <mi>i</mi>
          <mo>=</mo>
          <mn>1</mn>
          <mo>,</mo>
          <mn>2</mn>
          <mo>,</mo>
          <mn>3</mn>
          <mo>,</mo>
          <mn>4</mn>
          <mo>,</mo>
          <mo>…</mo>
          <mo>)</mo>
        </mrow>
      </mtd>
    </mtr>
  </mtable>
</semantics></math><span class="eq-number">(18)</span>

如图3所示,振型<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>可以相应计算.

<img src="assets/figures/fig-03-1.jpg" loading="lazy" alt="图 3">

图3 振型:(a)<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mn>1</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,(b)<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mn>2</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,(c)<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mn>3</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,(d)<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mn>4</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>。

每种模式对总体反应的贡献均以相应的预测系数<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>加权,其动态由下列因素给出:

<math display="block"><semantics>
  <mrow>
    <msub>
      <mover accent="true">
        <mi>q</mi>
        <mo>¨</mo>
      </mover>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>+</mo>
    <mi>β</mi>
    <msubsup>
      <mi>ω</mi>
      <mi>i</mi>
      <mn>2</mn>
    </msubsup>
    <msub>
      <mover accent="true">
        <mi>q</mi>
        <mo>˙</mo>
      </mover>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>+</mo>
    <msubsup>
      <mi>ω</mi>
      <mi>i</mi>
      <mn>2</mn>
    </msubsup>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <mn>0</mn>
  </mrow>
</semantics></math><span class="eq-number">(19)</span>

其中<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>ω</mi>
      <mi>i</mi>
    </msub>
    <mo>=</mo>
    <msqrt>
      <msub>
        <mi>λ</mi>
        <mi>i</mi>
      </msub>
    </msqrt>
  </mrow>
</semantics></math>是i-th模式的固有频率. 预测系数<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,在模式上以较大的等元值衰变更快. 在极短的时间内,只有对应于等元值较小的模式的<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>将保留下来,代表着系统的主要动力学. 因此,我们可以将国家扩张<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>缩短为最初的几个模式。

<math display="block"><semantics>
  <mrow>
    <mi>w</mi>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <munderover>
      <mo>∑</mo>
      <mrow>
        <mi>i</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <msub>
        <mi>N</mi>
        <mi>modal</mi>
      </msub>
    </munderover>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math><span class="eq-number">(20)</span>

其中<math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>modal</mi>
  </msub>
</semantics></math>是选择足以表示近似值的模式的数量。 关于系统动态的主要信息现在被封装在前几个模式的<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>中. 预测系数<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>q</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>是将反应<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>投射到振型函数<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>上,大约可以使用估计状态足够多的离散点<math display="inline"><semantics>
  <mrow>
    <mover accent="true">
      <mi>w</mi>
      <mo>^</mo>
    </mover>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>进行计算。

<math display="block"><semantics>
  <mrow>
    <msub>
      <mover accent="true">
        <mi>q</mi>
        <mo>^</mo>
      </mover>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <munderover>
      <mo>∑</mo>
      <mrow>
        <mi>j</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <mi>Z</mi>
    </munderover>
    <mover accent="true">
      <mi>w</mi>
      <mo>^</mo>
    </mover>
    <mrow>
      <mo>(</mo>
      <msub>
        <mi>x</mi>
        <mi>j</mi>
      </msub>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>·</mo>
    <msub>
      <mi>W</mi>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <msub>
        <mi>x</mi>
        <mi>j</mi>
      </msub>
      <mo>)</mo>
    </mrow>
    <mo>.</mo>
  </mrow>
</semantics></math><span class="eq-number">(21)</span>

我们把空间坐标X分解成离散位置 <math display="inline"><semantics>
  <msub>
    <mi>x</mi>
    <mi>j</mi>
  </msub>
</semantics></math> 上面方程中具有相同空格的分区,其中Z表示离散点数。

现在,我们可以设计损失功能,<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mrow>
      <mi>v</mi>
      <mi>s</mi>
    </mrow>
  </msub>
</semantics></math>,基于主导振动模式信息,<math display="inline"><semantics>
  <mrow>
    <msub>
      <mover accent="true">
        <mi>q</mi>
        <mo>^</mo>
      </mover>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>. 为了实现最大振动抑制,我们要求模式系数<math display="inline"><semantics>
  <mrow>
    <msub>
      <mover accent="true">
        <mi>q</mi>
        <mo>^</mo>
      </mover>
      <mi>i</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>尽可能接近零。 如果只考虑一种模式,损失函数可以设计如下:

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">L</mi>
      <msub>
        <mi>modal</mi>
        <mi>i</mi>
      </msub>
    </msub>
    <mo>=</mo>
    <munderover>
      <mo>∑</mo>
      <mrow>
        <mi>k</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <msub>
        <mi>N</mi>
        <mi>T</mi>
      </msub>
    </munderover>
    <msub>
      <mover accent="true">
        <mi>q</mi>
        <mo>^</mo>
      </mover>
      <mi>i</mi>
    </msub>
    <msup>
      <mrow>
        <mo>(</mo>
        <msub>
          <mi>t</mi>
          <mi>k</mi>
        </msub>
        <mo>)</mo>
      </mrow>
      <mn>2</mn>
    </msup>
    <mo>,</mo>
  </mrow>
</semantics></math><span class="eq-number">(22)</span>

其中,我们在离散时间对模式系数误差进行取样,其中<math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>T</mi>
  </msub>
</semantics></math>代表样本次数。 损失功能很容易通过不同模式损失的加权总和来考虑更多的模式。

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <munderover>
      <mo>∑</mo>
      <mrow>
        <mi>i</mi>
        <mo>=</mo>
        <mn>1</mn>
      </mrow>
      <msub>
        <mi>N</mi>
        <mi>modal</mi>
      </msub>
    </munderover>
    <msub>
      <mi>γ</mi>
      <mi>i</mi>
    </msub>
    <msub>
      <mi mathvariant="script">L</mi>
      <msub>
        <mi>modal</mi>
        <mi>i</mi>
      </msub>
    </msub>
    <mo>,</mo>
  </mrow>
</semantics></math><span class="eq-number">(23)</span>

其中<math display="inline"><semantics>
  <msub>
    <mi>γ</mi>
    <mi>i</mi>
  </msub>
</semantics></math>是i-th模式的标尺重量。

这个扩展允许我们在多模式情景中直接解决输入-形状指令,如果我们将其作为偏移状态的一个功能,<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,来评价系统的振动水平,在其中<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>vs</mi>
    </msub>
    <mo>=</mo>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>modal</mi>
    </msub>
  </mrow>
</semantics></math>. 由于它代表了关于灵活动态的主导振动模式信息,它可以引导网络培训走向一个主导系数空间,在这个空间中,灵活动态可以准确近似,运动可以适当确定。

在这种带有<math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>modal</mi>
  </msub>
</semantics></math>模式的多模场景中,输入-形状指令中的冲动次数<math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">u</mi>
    <mo>=</mo>
    <mrow>
      <mo fence="true" stretchy="true">[</mo><mi mathvariant="bold-italic">A</mi>
      <mo>,</mo>
      <mi mathvariant="bold-italic">τ</mi>
    <mo fence="true" stretchy="true">]</mo></mrow>
  </mrow>
</semantics></math>,可以选择为<math display="inline"><semantics>
  <mrow>
    <mn>2</mn>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>+</mo>
    <mn>1</mn>
  </mrow>
</semantics></math>[14].

### 3.4. 两阶段训练

在拟议的PINN解析器中,有两类可列车参数:网络参数<math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math>,冲动指令<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>. 网络参数<math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math>,主要训练以满足受支配的PDE约束,而冲动指令<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>则设计用于振动抑制. 他们很难同时接受培训,以便组成两个目标。 为有效培训,我们提出分两阶段的战略,将参数学习过程分解为粗细调试阶段和综合目标精细调试阶段.

粗度调图阶段:网络参数选择

在粗调阶段,我们侧重于确定PDEs所代表的灵活系统的网络参数。 在这一阶段,只考虑物理模型的限制。

<math display="block"><semantics>
  <mrow>
    <msubsup>
      <mi>θ</mi>
      <mi>w</mi>
      <mrow>
        <mo>*</mo>
        <mo>′</mo>
      </mrow>
    </msubsup>
    <mo>=</mo>
    <munder>
      <mrow>
        <mo form="prefix">arg</mo>
        <mo movablelimits="true" form="prefix">min</mo>
      </mrow>
      <msub>
        <mi>θ</mi>
        <mi>w</mi>
      </msub>
    </munder>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>PINN</mi>
    </msub>
  </mrow>
</semantics></math><span class="eq-number">(24)</span>

在这个阶段,冲动指令<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>,得到并固定. 从随机初始化的网络参数<math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mn>0</mn>
  </msubsup>
</semantics></math>开始,我们采用梯度优化法寻找一套最佳值<math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mrow>
      <mo>*</mo>
      <mo>′</mo>
    </mrow>
  </msubsup>
</semantics></math>,将系统模型丢失功能最小化<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PINN</mi>
  </msub>
</semantics></math>. 在每次迭代 k 期间,参数更新如下:

<math display="block"><semantics>
  <mrow>
    <msubsup>
      <mi>θ</mi>
      <mi>w</mi>
      <mrow>
        <mi>k</mi>
        <mo>+</mo>
        <mn>1</mn>
      </mrow>
    </msubsup>
    <mo>=</mo>
    <msubsup>
      <mi>θ</mi>
      <mi>w</mi>
      <mi>k</mi>
    </msubsup>
    <mo>−</mo>
    <msup>
      <mi>η</mi>
      <mrow>
        <mo>(</mo>
        <mi>k</mi>
        <mo>)</mo>
      </mrow>
    </msup>
    <msub>
      <mo>∇</mo>
      <msub>
        <mi>θ</mi>
        <mi>w</mi>
      </msub>
    </msub>
    <msub>
      <mi mathvariant="script">L</mi>
      <mi>PINN</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <msubsup>
        <mi>θ</mi>
        <mi>w</mi>
        <mi>k</mi>
      </msubsup>
      <mo>)</mo>
    </mrow>
    <mo>,</mo>
  </mrow>
</semantics></math><span class="eq-number">(25)</span>

为了提高培训效率和统一性,采用了StepLR学习率计时器。 此调度器将学习速率衰减为: <math display="inline"><semantics>
  <mi>γ</mi>
</semantics></math> 每个时代,遵循规则

<math display="block"><semantics>
  <mrow>
    <msup>
      <mi>η</mi>
      <mrow>
        <mo>(</mo>
        <mi>k</mi>
        <mo>)</mo>
      </mrow>
    </msup>
    <mo>=</mo>
    <msub>
      <mi>η</mi>
      <mn>0</mn>
    </msub>
    <mo>·</mo>
    <msup>
      <mi>γ</mi>
      <mrow>
        <mo>⌊</mo>
        <mstyle scriptlevel="0" displaystyle="true">
          <mfrac>
            <mi>k</mi>
            <mi>s</mi>
          </mfrac>
        </mstyle>
        <mo>⌋</mo>
      </mrow>
    </msup>
    <mo>,</mo>
  </mrow>
</semantics></math><span class="eq-number">(26)</span>

其中<math display="inline"><semantics>
  <msub>
    <mi>η</mi>
    <mn>0</mn>
  </msub>
</semantics></math>为初始学习率,s表示学习率在之后衰减的时代数<math display="inline"><semantics>
  <mi>γ</mi>
</semantics></math>.

这些学习到的网络参数对于有效处理PDE的动态至关重要,并且是随后振动抑制优化的基础.

精细调试阶段: 学习优化冲动命令

在第二阶段,我们利用既有的网络结构<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>,利用学到的网络参数<math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mrow>
      <mo>*</mo>
      <mo>′</mo>
    </mrow>
  </msubsup>
</semantics></math>,并通过引入输入-成形指令<math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">u</mi>
    <mo>=</mo>
    <mo>[</mo>
    <mi mathvariant="bold-italic">A</mi>
    <mo>,</mo>
    <mi mathvariant="bold-italic">τ</mi>
    <mo>]</mo>
  </mrow>
</semantics></math>加以增强,作为神经网络内的可训练参数. 这一阶段涉及尽量减少复合损失功能<math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math>,包括系统模型残基和额外的振动模式残基。

<math display="block"><semantics>
  <mrow>
    <mrow>
      <mo>(</mo>
      <msubsup>
        <mi>θ</mi>
        <mi>w</mi>
        <mo>*</mo>
      </msubsup>
      <mo>,</mo>
      <msup>
        <mi mathvariant="bold-italic">u</mi>
        <mo>*</mo>
      </msup>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <munder>
      <mrow>
        <mo form="prefix">arg</mo>
        <mo movablelimits="true" form="prefix">min</mo>
      </mrow>
      <mrow>
        <msub>
          <mi>θ</mi>
          <mi>w</mi>
        </msub>
        <mo>,</mo>
        <mi mathvariant="bold-italic">u</mi>
      </mrow>
    </munder>
    <mi mathvariant="script">L</mi>
  </mrow>
</semantics></math><span class="eq-number">(27)</span>

化合物损失函数<math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math>中的权重<math display="inline"><semantics>
  <mi>λ</mi>
</semantics></math>,根据振动压制性能的优先次序进行调整. 这些权重的确切值是根据初步训练的观测结果选择的,目的是尽可能有效地尽量减少残余振动,同时保持模型的准确性(即确保模型的制约得到满足)。 在这个微调阶段,网络参数<math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math>被初始化为在第一阶段获得的最佳值<math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mrow>
      <mo>*</mo>
      <mo>′</mo>
    </mrow>
  </msubsup>
</semantics></math>,冲动指令<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>被初始化为在第一阶段使用的值. 现按照下列规则同时予以更新:

<math display="block"><semantics>
  <mtable displaystyle="true">
    <mtr>
      <mtd columnalign="right">
        <msubsup>
          <mi>θ</mi>
          <mi>w</mi>
          <mrow>
            <mi>k</mi>
            <mo>+</mo>
            <mn>1</mn>
          </mrow>
        </msubsup>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mo>=</mo>
          <msubsup>
            <mi>θ</mi>
            <mi>w</mi>
            <mi>k</mi>
          </msubsup>
          <mo>−</mo>
          <msup>
            <mi>η</mi>
            <mrow>
              <mo>(</mo>
              <mi>k</mi>
              <mo>)</mo>
            </mrow>
          </msup>
          <msub>
            <mo>∇</mo>
            <msub>
              <mi>θ</mi>
              <mi>w</mi>
            </msub>
          </msub>
          <mi mathvariant="script">L</mi>
          <mrow>
            <mo>(</mo>
            <msubsup>
              <mi>θ</mi>
              <mi>w</mi>
              <mi>k</mi>
            </msubsup>
            <mo>,</mo>
            <msup>
              <mrow>
                <mi mathvariant="bold-italic">u</mi>
              </mrow>
              <mi>k</mi>
            </msup>
            <mo>)</mo>
          </mrow>
          <mo>,</mo>
        </mrow>
      </mtd>
    </mtr>
    <mtr>
      <mtd columnalign="right">
        <msup>
          <mrow>
            <mi mathvariant="bold-italic">u</mi>
          </mrow>
          <mrow>
            <mi>k</mi>
            <mo>+</mo>
            <mn>1</mn>
          </mrow>
        </msup>
      </mtd>
      <mtd columnalign="left">
        <mrow>
          <mo>=</mo>
          <msup>
            <mrow>
              <mi mathvariant="bold-italic">u</mi>
            </mrow>
            <mi>k</mi>
          </msup>
          <mo>−</mo>
          <msup>
            <mi>η</mi>
            <mrow>
              <mo>(</mo>
              <mi>k</mi>
              <mo>)</mo>
            </mrow>
          </msup>
          <msub>
            <mo>∇</mo>
            <mi mathvariant="bold-italic">u</mi>
          </msub>
          <mi mathvariant="script">L</mi>
          <mrow>
            <mo>(</mo>
            <msubsup>
              <mi>θ</mi>
              <mi>w</mi>
              <mi>k</mi>
            </msubsup>
            <mo>,</mo>
            <msup>
              <mrow>
                <mi mathvariant="bold-italic">u</mi>
              </mrow>
              <mi>k</mi>
            </msup>
            <mo>)</mo>
          </mrow>
        </mrow>
      </mtd>
    </mtr>
  </mtable>
</semantics></math><span class="eq-number">(28)</span>

学习速率<math display="inline"><semantics>
  <msup>
    <mi>η</mi>
    <mrow>
      <mo>(</mo>
      <mi>k</mi>
      <mo>)</mo>
    </mrow>
  </msup>
</semantics></math>,按照"方程式"(26)中描述的同样规则衰减. 最终,训练产生一个优化的控制解决方案<math display="inline"><semantics>
  <msup>
    <mrow>
      <mi mathvariant="bold-italic">u</mi>
    </mrow>
    <mo>*</mo>
  </msup>
</semantics></math>,以及相应的改进系统响应<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>,带有网络参数<math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mo>*</mo>
  </msubsup>
</semantics></math>,从而在准确的建模系统动态和减轻不良振动之间实现有效的平衡.

## 4. 前馈控制

拟议的PINN解析器提供了计划运动<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,可以用作控制器的参考轨迹. 它还为便利控制设计提供了估计状态。

在这种弹性链接系统中,带有驱动装置的推车被建模为带有质量<math display="inline"><semantics>
  <msub>
    <mi>m</mi>
    <mi>c</mi>
  </msub>
</semantics></math>的刚性车体,能够沿着<math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math> - 惯性参考坐标系统的轴线进行翻译运动<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math>. 警力<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>F</mi>
      <mi>c</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,以<math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math>-轴<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math>方向行驶的推车作为控制输入. Müller等人著. [7] 提出了一种向导控制算法,用于计算力<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>F</mi>
      <mi>c</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,在推车上操作如下:

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi>F</mi>
      <mi>c</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <msub>
      <mi>m</mi>
      <mi>c</mi>
    </msub>
    <mi>a</mi>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>−</mo>
    <mi>E</mi>
    <mi>I</mi>
    <msubsup>
      <mi>w</mi>
      <mi>c</mi>
      <mo>‴</mo>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>−</mo>
    <mi>β</mi>
    <mi>E</mi>
    <mi>I</mi>
    <msubsup>
      <mover accent="true">
        <mi>w</mi>
        <mo>˙</mo>
      </mover>
      <mi>c</mi>
      <mo>‴</mo>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math><span class="eq-number">(29)</span>

这种向导控制算法需要了解车的加速度,<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,束偏移,<math display="inline"><semantics>
  <mrow>
    <mover accent="true">
      <mi>w</mi>
      <mo>^</mo>
    </mover>
    <mrow>
      <mo>(</mo>
      <mi>x</mi>
      <mo>,</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,及其衍生物. 在常规方法中,加速度是预先设定的参考轨迹,而偏移及其衍生物则使用弹性系统模型进行估计. 这些估算通常采用有限偏差或有限要素方法。

拟议的PINN方法的一个优点是,控制器所需的知识可以直接从网络的学习结果中获得. 通过利用在神经网络培训第二阶段所学的输入-形状指令<math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math>,车的加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,可以使用演化方法计算,如Equation(11)所述. 此外,神经网络的输出<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>是对偏移的适当估计。 因此,<math display="inline"><semantics>
  <mrow>
    <msubsup>
      <mover accent="true">
        <mi>w</mi>
        <mo>˙</mo>
      </mover>
      <mi>c</mi>
      <mrow>
        <mo>‴</mo>
      </mrow>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>和<math display="inline"><semantics>
  <mrow>
    <msubsup>
      <mi>w</mi>
      <mi>c</mi>
      <mrow>
        <mo>‴</mo>
      </mrow>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>可以从网络的产出<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>中直接计算。 与常规方法相比,我们的方法使用PINN结果直接计算控制信号. 这通过利用神经网络学习基础物理和动力学的能力来简化这一过程,从而通过复杂的系统盘片化方法减少对状态估计的依赖.

## 5. 仿真结果

本节通过仿真评估所提 PINN 方法在柔性系统运动时的抑振效果。首先在仅考虑一阶模态时与传统 ZV 和 ZVD 方法比较，再加入多阶模态并分析其效果，最后验证基于 PINN 的前馈控制设计。

在我们的模拟实验中,弹性束的参数如下:<math display="inline"><semantics>
  <mrow>
    <mi>l</mi>
    <mo>=</mo>
    <mn>1.9</mn>
    <mspace width="0.166667em"></mspace>
    <mi mathvariant="normal">m</mi>
  </mrow>
</semantics></math>,<math display="inline"><semantics>
  <mrow>
    <mi>ρ</mi>
    <mi>A</mi>
    <mo>=</mo>
    <mn>0.86</mn>
    <mspace width="0.166667em"></mspace>
    <mrow>
      <mi>kg</mi>
      <mo>/</mo>
      <mi mathvariant="normal">m</mi>
    </mrow>
  </mrow>
</semantics></math>,<math display="inline"><semantics>
  <mrow>
    <mi>E</mi>
    <mi>I</mi>
    <mo>=</mo>
    <mn>10</mn>
    <mspace width="0.166667em"></mspace>
    <mi>Nm</mi>
  </mrow>
</semantics></math>,<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>m</mi>
      <mi>t</mi>
    </msub>
    <mo>=</mo>
    <mn>0.04</mn>
    <mspace width="0.166667em"></mspace>
    <mi>kg</mi>
  </mrow>
</semantics></math>,<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>J</mi>
      <mi>t</mi>
    </msub>
    <mo>=</mo>
    <mn>1.5</mn>
    <mo>·</mo>
    <msup>
      <mn>10</mn>
      <mrow>
        <mo>−</mo>
        <mn>5</mn>
      </mrow>
    </msup>
    <mspace width="0.166667em"></mspace>
    <mi>kg</mi>
    <mo>·</mo>
    <msup>
      <mi mathvariant="normal">m</mi>
      <mn>2</mn>
    </msup>
  </mrow>
</semantics></math>,<math display="inline"><semantics>
  <mrow>
    <mi>β</mi>
    <mo>=</mo>
    <mn>5.38</mn>
    <mo>·</mo>
    <msup>
      <mn>10</mn>
      <mrow>
        <mo>−</mo>
        <mn>4</mn>
      </mrow>
    </msup>
  </mrow>
</semantics></math>,和<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>m</mi>
      <mi>c</mi>
    </msub>
    <mo>=</mo>
    <mn>8.64</mn>
    <mspace width="4.pt"></mspace>
    <mi>kg</mi>
  </mrow>
</semantics></math>. 模拟模型和这些系统参数是基于现实世界的应用和实验数据[7]. 该车沿<math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math>-惯性参考坐标系统的轴向移动<math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math>,并预设加速度<math display="inline"><semantics>
  <msub>
    <mi>a</mi>
    <mn>0</mn>
  </msub>
</semantics></math>,具体如下:

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi>a</mi>
      <mn>0</mn>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
    <mo>=</mo>
    <mrow>
      <mo fence="true" stretchy="true">{</mo><mtable>
        <mtr>
          <mtd columnalign="left">
            <mrow>
              <mn>0</mn>
              <mspace width="1.em"></mspace>
              <msup>
                <mrow>
                  <mi mathvariant="normal">m</mi>
                  <mo>/</mo>
                  <mi mathvariant="normal">s</mi>
                </mrow>
                <mn>2</mn>
              </msup>
              <mo>,</mo>
            </mrow>
          </mtd>
          <mtd columnalign="left">
            <mrow>
              <mi>t</mi>
              <mo>∈</mo>
              <mo>{</mo>
              <mo>[</mo>
              <mn>0</mn>
              <mo>,</mo>
              <mn>2</mn>
              <mo>)</mo>
              <mo>∪</mo>
              <mo>[</mo>
              <mn>4</mn>
              <mo>,</mo>
              <mn>5</mn>
              <mo>)</mo>
              <mo>∪</mo>
              <mo>[</mo>
              <mn>7</mn>
              <mo>,</mo>
              <mn>10</mn>
              <mo>]</mo>
              <mo>}</mo>
              <mspace width="0.166667em"></mspace>
              <mi mathvariant="normal">s</mi>
              <mo>,</mo>
            </mrow>
          </mtd>
        </mtr>
        <mtr>
          <mtd columnalign="left">
            <mrow>
              <mn>2</mn>
              <mspace width="1.em"></mspace>
              <msup>
                <mrow>
                  <mi mathvariant="normal">m</mi>
                  <mo>/</mo>
                  <mi mathvariant="normal">s</mi>
                </mrow>
                <mn>2</mn>
              </msup>
              <mo>,</mo>
            </mrow>
          </mtd>
          <mtd columnalign="left">
            <mrow>
              <mi>t</mi>
              <mo>∈</mo>
              <mo>{</mo>
              <mo>[</mo>
              <mn>2</mn>
              <mo>,</mo>
              <mn>3</mn>
              <mo>)</mo>
              <mo>∪</mo>
              <mo>[</mo>
              <mn>6</mn>
              <mo>,</mo>
              <mn>7</mn>
              <mo>)</mo>
              <mo>}</mo>
              <mspace width="0.166667em"></mspace>
              <mi mathvariant="normal">s</mi>
              <mo>,</mo>
            </mrow>
          </mtd>
        </mtr>
        <mtr>
          <mtd columnalign="left">
            <mrow>
              <mo>−</mo>
              <mn>2</mn>
              <mspace width="1.em"></mspace>
              <msup>
                <mrow>
                  <mi mathvariant="normal">m</mi>
                  <mo>/</mo>
                  <mi mathvariant="normal">s</mi>
                </mrow>
                <mn>2</mn>
              </msup>
              <mo>,</mo>
            </mrow>
          </mtd>
          <mtd columnalign="left">
            <mrow>
              <mi>t</mi>
              <mo>∈</mo>
              <mo>{</mo>
              <mo>[</mo>
              <mn>3</mn>
              <mo>,</mo>
              <mn>4</mn>
              <mo>)</mo>
              <mo>∪</mo>
              <mo>[</mo>
              <mn>5</mn>
              <mo>,</mo>
              <mn>6</mn>
              <mo>)</mo>
              <mo>}</mo>
              <mspace width="0.166667em"></mspace>
              <mi mathvariant="normal">s</mi>
            </mrow>
          </mtd>
        </mtr>
      </mtable>
    </mrow>
  </mrow>
</semantics></math><span class="eq-number">(30)</span>

该车向航站楼前进,加速度阶段为<math display="inline"><semantics>
  <mrow>
    <mn>2</mn>
    <mspace width="4pt"></mspace>
    <msup>
      <mrow>
        <mi mathvariant="normal">m</mi>
        <mo>/</mo>
        <mi mathvariant="normal">s</mi>
      </mrow>
      <mn>2</mn>
    </msup>
  </mrow>
</semantics></math>,减速阶段为<math display="inline"><semantics>
  <mrow>
    <mo>−</mo>
    <mn>2</mn>
    <mspace width="4pt"></mspace>
    <msup>
      <mrow>
        <mi mathvariant="normal">m</mi>
        <mo>/</mo>
        <mi mathvariant="normal">s</mi>
      </mrow>
      <mn>2</mn>
    </msup>
  </mrow>
</semantics></math>,然后以类似方式返回原产地. 根据这一设定,该车在当时<math display="inline"><semantics>
  <mrow>
    <mi>t</mi>
    <mo>=</mo>
    <mn>7</mn>
    <mspace width="4.pt"></mspace>
    <mi mathvariant="normal">s</mi>
  </mrow>
</semantics></math>返回原产地.

我们提出两个指数来评价灵活系统的振动抑制性能。 第一种是最大残余振动,定义为推车返回原产地后弹性链路顶部振动的最大绝对值.

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">R</mi>
      <mo movablelimits="true" form="prefix">max</mo>
    </msub>
    <mo>=</mo>
    <munder>
      <mo movablelimits="true" form="prefix">max</mo>
      <mrow>
        <mi>t</mi>
        <mo>∈</mo>
        <mrow>
          <mo fence="true" stretchy="true">(</mo><msub>
            <mi>t</mi>
            <mi>end</mi>
          </msub>
          <mo>,</mo>
          <mi>T</mi>
        <mo fence="true" stretchy="true">)</mo></mrow>
        <mo>,</mo>
        <mi>x</mi>
        <mo>∈</mo>
        <mi>l</mi>
      </mrow>
    </munder>
    <mrow>
      <mo>|</mo>
      <mi>w</mi>
      <mrow>
        <mo>(</mo>
        <mi>x</mi>
        <mo>,</mo>
        <mi>t</mi>
        <mo>)</mo>
      </mrow>
      <mo>|</mo>
    </mrow>
    <mo>,</mo>
  </mrow>
</semantics></math><span class="eq-number">(31)</span>

其中<math display="inline"><semantics>
  <msub>
    <mi>t</mi>
    <mi>end</mi>
  </msub>
</semantics></math>表示运货车返回原产地的时间,<math display="inline"><semantics>
  <mrow>
    <mi>T</mi>
    <mo>=</mo>
    <mn>10</mn>
    <mspace width="4.pt"></mspace>
    <mi mathvariant="normal">s</mi>
  </mrow>
</semantics></math>是考虑进行评价的最后时间。 第二个指数是总残余振动,计算为推车返回原产地后整个梁沿振动的绝对值之和.

<math display="block"><semantics>
  <mrow>
    <msub>
      <mi mathvariant="script">R</mi>
      <mi>total</mi>
    </msub>
    <mo>=</mo>
    <msubsup>
      <mo>∫</mo>
      <mrow>
        <msub>
          <mi>t</mi>
          <mi>end</mi>
        </msub>
      </mrow>
      <mi>T</mi>
    </msubsup>
    <msubsup>
      <mo>∫</mo>
      <mn>0</mn>
      <mi>l</mi>
    </msubsup>
    <mrow>
      <mo>|</mo>
      <mi>w</mi>
      <mrow>
        <mo>(</mo>
        <mi>x</mi>
        <mo>,</mo>
        <mi>t</mi>
        <mo>)</mo>
      </mrow>
      <mo>|</mo>
    </mrow>
    <mi>d</mi>
    <mi>x</mi>
    <mi>d</mi>
    <mi>t</mi>
    <mo>.</mo>
  </mrow>
</semantics></math><span class="eq-number">(32)</span>

实验中的PINN设计采用5个隐藏层的网络,每个层包含50个神经元,输出层则使用单个神经元. 双曲正切(tanh)激活功能用于隐藏层中. 按照拟议更新规则,采用两阶段培训计划更新网络参数,初始学习率为: <math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>η</mi>
      <mn>0</mn>
    </msub>
    <mo>=</mo>
    <msup>
      <mn>10</mn>
      <mrow>
        <mo>−</mo>
        <mn>3</mn>
      </mrow>
    </msup>
  </mrow>
</semantics></math>  .

### 5.1. 单模态输入整形

第一组仿真仅考虑一阶振动模态，对比常规 ZV、ZVD 与本文的 PINN 输入整形方法。

在拟议的PINN方法的设计中,具有第一种模式<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <msub>
      <mi>modal</mi>
      <mn>1</mn>
    </msub>
  </msub>
</semantics></math>的模型丢失功能是使用网络输出在Equation(22)中显示的构造. 为估计而取样了具体数目的离散spatiotoporal points,<math display="inline"><semantics>
  <mrow>
    <mo>(</mo>
    <msub>
      <mi>x</mi>
      <mi>j</mi>
    </msub>
    <mo>,</mo>
    <msub>
      <mi>t</mi>
      <mi>k</mi>
    </msub>
    <mo>)</mo>
  </mrow>
</semantics></math>。 x采样点相当远,分布范围为<math display="inline"><semantics>
  <mrow>
    <mi>Z</mi>
    <mo>=</mo>
    <mn>100</mn>
  </mrow>
</semantics></math>点<math display="inline"><semantics>
  <mrow>
    <mi>x</mi>
    <mo>∈</mo>
    <mo>[</mo>
    <mn>0</mn>
    <mo>,</mo>
    <mn>1.9</mn>
    <mo>]</mo>
    <mspace width="4.pt"></mspace>
    <mi mathvariant="normal">m</mi>
  </mrow>
</semantics></math>. T抽样点是随机选择的,在间隔<math display="inline"><semantics>
  <mrow>
    <mi>t</mi>
    <mo>∈</mo>
    <mo>[</mo>
    <mn>7</mn>
    <mo>,</mo>
    <mn>10</mn>
    <mo>]</mo>
    <mspace width="4.pt"></mspace>
    <mi mathvariant="normal">s</mi>
  </mrow>
</semantics></math>内有<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>T</mi>
    </msub>
    <mo>=</mo>
    <mn>20</mn>
  </mrow>
</semantics></math>点,以捕捉推车返回原产地时的第一种模式的特征. 第一种模式的输入-形状冲动,使用常规的ZV和ZVD形状器(分别涉及2和3个脉冲),使用方程式(12)和(13)进行计算. 图4说明了不同输入整形方法的解决方案,其中分别介绍了冲动,形状加速度,<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>,以及ZV形状器,ZVD形状器和拟议的PINN方法的相应移位. 图5显示不同运动的振动结果<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>。 为了进行更好的比较,灵活机械臂随时间推移对不同运动的尖端振动都用同一图绘制.

<img src="assets/figures/fig-04-1.jpg" loading="lazy" alt="图 4">

图 4. （a）输入整形器的脉冲。（b）小车规划加速度。（c）小车规划轨迹。三组子图均按 ZV、ZVD、PINN 从左至右排列。

<img src="assets/figures/fig-05-1.jpg" loading="lazy" alt="图 5">

图5 对不同运动的偏移比较。 (a) Spatiotemporal偏移函数，<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> : (左)无输入整形器，(中左)ZV, (中右)ZVD, (右)PINN. (b) 梁尖端的偏移: (左)无输入整形器，(中左)ZV, (中右)ZVD, (右)PINN.

与非形状运动相比,所有三个输入整形器都表现出一定程度的抑制振动的能力. 使用最大残余振动指数<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">R</mi>
    <mi>max</mi>
  </msub>
</semantics></math>和总残余振动指数<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">R</mi>
    <mi>total</mi>
  </msub>
</semantics></math>对总体性能进行评估,其数值见表1。 虽然所有形状器都表现出振动减震效应,但拟议的PINN形状器在两个指数中都取得了最佳的性能.

表1.按部门开列的所需资源 (千美元) ZV,ZVD,和PINN溶液的最大余震和总余震的比较。

表 2 中，各整形方案的一阶模态损失近似相等，说明它们在抑制一阶振动方面的效果相当。常规 ZV 和 ZVD 只显式考虑一阶模态，而 PINN 在保持一阶振动较低的同时有机会获得更好的整体抑振结果。因此，即使三种方法都按一阶模态设计，PINN 的整体指标仍更好。

表2.按区域分列的2004-2005两年期收入和支出报表 ZV,ZVD,和PINN解决方案的第一种模式中的 Modal lose, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>modal</mi>
  </msub>
</semantics></math>.

### 5.2. 多模态输入整形

通过将额外的振动模式纳入损失函数,可以进一步提高拟议的PINN方法的总体性能. 我们在总共10届会议中以多种方式测试了该方法,从<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>1</mn>
  </mrow>
</semantics></math>到<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>10</mn>
  </mrow>
</semantics></math>不等。 与<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>1</mn>
    <mo>,</mo>
    <mn>2</mn>
    <mo>,</mo>
    <mn>3</mn>
    <mo>,</mo>
    <mo>…</mo>
    <mo>,</mo>
    <mn>10</mn>
  </mrow>
</semantics></math>的会议的冲动次数分别为<math display="inline"><semantics>
  <mrow>
    <mn>3</mn>
    <mo>,</mo>
    <mn>5</mn>
    <mo>,</mo>
    <mn>7</mn>
    <mo>,</mo>
    <mo>…</mo>
    <mo>,</mo>
    <mn>21</mn>
  </mrow>
</semantics></math>。 对于多种模式的模式损失函数,重量<math display="inline"><semantics>
  <msub>
    <mi>γ</mi>
    <mi>i</mi>
  </msub>
</semantics></math>被设定为1,这意味着没有应用额外的重量系数. 对于每一种特定模式一,模式损失功能<math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <msub>
      <mi>modal</mi>
      <mi>i</mi>
    </msub>
  </msub>
</semantics></math>,其取样方式与单模式案例相同。 图6显示了与<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>1</mn>
    <mo>,</mo>
    <mn>2</mn>
    <mo>,</mo>
    <mn>5</mn>
    <mo>,</mo>
    <mn>9</mn>
  </mrow>
</semantics></math>同课的训练有素的冲动,以及相应形状的加速度和推车的迁移情况。

<img src="assets/figures/fig-06-1.jpg" loading="lazy" alt="图 6">

图6 采用基于PINN的输入整形器，用于1,2,5和9种模式的小车推力(a),加速度(b)和轨迹(c). 每个子图对应不同的模式配置，如标签。 (a) 输入整形器的Impuls: (左) 1模式，(中-左) 2模式，(中-右) 5模式，(右) 9模式。 (b) 计划车的加速度: (左) 1模式，(中-左) 2模式，(中-右) 5模式，(右) 9模式。 (c) 计划车的轨迹: (左) 1模式，(中-左) 2模式，(中-右) 5模式，(右) 9模式。

图7显示了它们的瞬间振动结果,特别是尖端的振动。 利用表3所列的残余振动指数来评价业绩。 随着被考虑模式数量的增加,加上相应的冲动量,拟议的PINN方法能够规划更平滑的运动,以减少整体的残余振动. 它在第八届会议后实现了大约<math display="inline"><semantics>
  <mrow>
    <mn>0.0008</mn>
    <mspace width="0.166667em"></mspace>
    <mi mathvariant="normal">m</mi>
  </mrow>
</semantics></math>的最小-最大残余振动,此后没有观察到进一步的减少。 这两种振动指数的下降趋势在图8和图9中明显可见。

<img src="assets/figures/fig-07-1.jpg" loading="lazy" alt="图 7">

图7 PINN 解决方案对 1, 2, 5 和 9 个模式的偏移 。 (a) Spatiotempor 偏移函数，<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> : (左) 1 模式，(中-左) 2 模式，(中-右) 5 模式，(右) 9 模式 : (b) 光线尖端的偏移 : (左) 1 模式，(中-左) 2 模式，(中-右) 5 模式，(右) 9 模式 。

表3.按部门开列的所需资源 不同模式的最大和总残余振动。

<img src="assets/figures/fig-08-1.jpg" loading="lazy" alt="图 8">

图 8. 不同模态数量下的最大残余振动。

<img src="assets/figures/fig-09-1.jpg" loading="lazy" alt="图 9">

图 9. 不同模态数量下的总残余振动。

考虑多阶模态时，传统方法的脉冲求解更复杂。文献 [14] 指出，要满足所有模态的约束，必须求解更多方程。复杂度随模态数量呈指数增长，使传统方法难以用于高阶系统。由于这一计算困难，本文未在多模态条件下对传统方法与 PINN 整形器进行直接比较。本文的仿真表明，PINN 方法在所考察的多模态情形下仍具有可行的计算开销和抑振效果。

总的来说,这些结果证实了基于PINN的输入整形技术在减少尖端和整个环节的残余振动方面的优异性能. 虽然传统的ZV和ZVD设计仅限于使用单一模式,但拟议的PINN方法可以很容易地结合多种模式来实现实质性的振动抑制. 这显示了PINN框架在处理实际应用的投入成型问题方面的灵活性和效率。

### 5.3. 前馈控制器设计

PINN结果可以直接应用于Equation(29)给出的feed-forward控制器设计. 我们使用PINN方法的最佳结果 与<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>10</mn>
  </mrow>
</semantics></math>在这个实验中用于控制算法。 受训练的冲动塑造的加速度<math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>被用作参考运动. 振动的部分衍生物<math display="inline"><semantics>
  <mrow>
    <msubsup>
      <mi>w</mi>
      <mi>c</mi>
      <mrow>
        <mo>′</mo>
        <mo>′</mo>
        <mo>′</mo>
      </mrow>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>和<math display="inline"><semantics>
  <mrow>
    <msubsup>
      <mover accent="true">
        <mi>w</mi>
        <mo>˙</mo>
      </mover>
      <mi>c</mi>
      <mrow>
        <mo>′</mo>
        <mo>′</mo>
        <mo>′</mo>
      </mrow>
    </msubsup>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>是从网络输出<math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math>计算出来的. 图10显示计算出的<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>F</mi>
      <mi>c</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math>,其中显示对运货车适用的控制力量的演变情况。

<img src="assets/figures/fig-10-1.jpg" loading="lazy" alt="图 10">

图10 feed-forward控制器，<math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>F</mi>
      <mi>c</mi>
    </msub>
    <mrow>
      <mo>(</mo>
      <mi>t</mi>
      <mo>)</mo>
    </mrow>
  </mrow>
</semantics></math> (中文(简体) ).

弹性系统产生的振动见图11。 据观察,在推车完成运动并返回原地后,振动和倾角振动均被显著压制. 基于PINN的输入整形器可与其他控制器一起使用,承担参考轨迹规划器和状态估计器的作用,在未来的工作中将予以处理.

<img src="assets/figures/fig-11-1.jpg" loading="lazy" alt="图 11">

图11 与模式10的向导控制器的向导响应 (a) Spatiotemporal偏转函数，<math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math>; (b) 尖端偏转。

## 6. 结论

本文使用物理信息神经网络（PINN）求解输入整形器的最优脉冲序列，以抑制柔性单连杆梁的振动。网络损失函数包含系统的物理约束和挠度振动的模态信息，训练后将搜得的脉冲序列与预设加速度卷积，得到小车的规划运动。网络可通过扩展损失函数纳入多个模态。作者报告，柔性单连杆系统的复杂运动仿真显示 PINN 方法具有良好的抑振效果，并讨论了将它用作运动规划器和状态估计器的可能性。多模态情况下的直接比较范围见第 5.2 节。

## 作者贡献

书面-原始草案,T.L.;书面-审查和编辑,T.X. 所有作者都阅读并同意了该手稿的出版版本.

## 经费来源

这次研究的部分经费来自中国国家自然科学基金会(编号:61703444)和中国广东省科技规划项目(编号:2021B1212040017).

## 数据可用性声明

本研究报告提出的原始意见载于本条款;可向相应的作者提出进一步询问。

## 利益冲突

提交人宣布没有利益冲突。

## 参考文献

Patidar, V.; Tiwari, R. Survey of robotic arm and parameters. In Proceedings of the 2016 International Conference on Computer Communication and Informatics (ICCCI), Coimbatore, India, 7–9 January 2016; IEEE: Piscataway, NJ, USA, 2016; pp. 1–6. [ <a href="https://scholar.google.com/scholar_lookup?title=Survey+of+robotic+arm+and+parameters&amp;conference=Proceedings+of+the+2016+International+Conference+on+Computer+Communication+and+Informatics+(ICCCI)&amp;author=Patidar,+V.&amp;author=Tiwari,+R.&amp;publication_year=2016&amp;pages=1%E2%80%936">Google Scholar</a> ]

Kanoh, H.; Tzafestas, S.; Lee, H.G.; Kalat, J. Modelling and control of flexible robot arms. In Proceedings of the 1986 25th IEEE Conference on Decision and Control, Athens, Greece, 10–12 December 1986; IEEE: Piscataway, NJ, USA, 1986; pp. 1866–1870. [ <a href="https://scholar.google.com/scholar_lookup?title=Modelling+and+control+of+flexible+robot+arms&amp;conference=Proceedings+of+the+1986+25th+IEEE+Conference+on+Decision+and+Control&amp;author=Kanoh,+H.&amp;author=Tzafestas,+S.&amp;author=Lee,+H.G.&amp;author=Kalat,+J.&amp;publication_year=1986&amp;pages=1866%E2%80%931870">Google Scholar</a> ]

Turner, J.D.; Chun, H.M. Optimal distributed control of a flexible spacecraft during a large-angle maneuver. J. Guid. Control Dyn. 1984, 7, 257–264. [ <a href="https://scholar.google.com/scholar_lookup?title=Optimal+distributed+control+of+a+flexible+spacecraft+during+a+large-angle+maneuver&amp;author=Turner,+J.D.&amp;author=Chun,+H.M.&amp;publication_year=1984&amp;journal=J.+Guid.+Control+Dyn.&amp;volume=7&amp;pages=257%E2%80%93264&amp;doi=10.2514/3.19853">Google Scholar</a> ] [ <a href="https://doi.org/10.2514/3.19853">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/11e11d617ba9588f4f5154facd8634fa">Scilit</a> ]

Churr, H.M.; Turner, J.D.; Juang, J.N. Disturbance-accommodating tracking maneuvers of flexible spacecraft. J. Astronaut. Sci. 1985, 33, 197–216. [ <a href="https://scholar.google.com/scholar_lookup?title=Disturbance-accommodating+tracking+maneuvers+of+flexible+spacecraft&amp;author=Churr,+H.M.&amp;author=Turner,+J.D.&amp;author=Juang,+J.N.&amp;publication_year=1985&amp;journal=J.+Astronaut.+Sci.&amp;volume=33&amp;pages=197%E2%80%93216">Google Scholar</a> ]

Kim, J.; de Mathelin, M.; Ikuta, K.; Kwon, D.S. Advancement of flexible robot technologies for endoluminal surgeries. Proc. IEEE 2022, 110, 909–931. [ <a href="https://scholar.google.com/scholar_lookup?title=Advancement+of+flexible+robot+technologies+for+endoluminal+surgeries&amp;author=Kim,+J.&amp;author=de+Mathelin,+M.&amp;author=Ikuta,+K.&amp;author=Kwon,+D.S.&amp;publication_year=2022&amp;journal=Proc.+IEEE&amp;volume=110&amp;pages=909%E2%80%93931&amp;doi=10.1109/JPROC.2022.3170109">Google Scholar</a> ] [ <a href="https://doi.org/10.1109/JPROC.2022.3170109">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/5489df0719d119ead2eba424656546cb">Scilit</a> ]

Omisore, O.M.; Han, S.; Xiong, J.; Li, H.; Li, Z.; Wang, L. A review on flexible robotic systems for minimally invasive surgery. IEEE Trans. Syst. Man Cybern. Syst. 2020, 52, 631–644. [ <a href="https://scholar.google.com/scholar_lookup?title=A+review+on+flexible+robotic+systems+for+minimally+invasive+surgery&amp;author=Omisore,+O.M.&amp;author=Han,+S.&amp;author=Xiong,+J.&amp;author=Li,+H.&amp;author=Li,+Z.&amp;author=Wang,+L.&amp;publication_year=2020&amp;journal=IEEE+Trans.+Syst.+Man+Cybern.+Syst.&amp;volume=52&amp;pages=631%E2%80%93644&amp;doi=10.1109/TSMC.2020.3026174">Google Scholar</a> ] [ <a href="https://doi.org/10.1109/TSMC.2020.3026174">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/ac1aa49e05ceba62efcfd79ccaee59ad">Scilit</a> ]

Müller, P.A.; Liu, S. Vibration control of a flexible single-link robot: A backstepping controller for distributed parameter systems. In Proceedings of the IECON 2014-40th Annual Conference of the IEEE Industrial Electronics Society, Dallas, TX, USA, 29 October–1 November 2014; IEEE: Piscataway, NJ, USA, 2014; pp. 2890–2896. [ <a href="https://scholar.google.com/scholar_lookup?title=Vibration+control+of+a+flexible+single-link+robot:+A+backstepping+controller+for+distributed+parameter+systems&amp;conference=Proceedings+of+the+IECON+2014-40th+Annual+Conference+of+the+IEEE+Industrial+Electronics+Society&amp;author=M%C3%BCller,+P.A.&amp;author=Liu,+S.&amp;publication_year=2014&amp;pages=2890%E2%80%932896">Google Scholar</a> ]

Benosman, M.; Le Vey, G. Control of flexible manipulators: A survey. Robotica 2004, 22, 533–545. [ <a href="https://scholar.google.com/scholar_lookup?title=Control+of+flexible+manipulators:+A+survey&amp;author=Benosman,+M.&amp;author=Le+Vey,+G.&amp;publication_year=2004&amp;journal=Robotica&amp;volume=22&amp;pages=533%E2%80%93545&amp;doi=10.1017/S0263574703005642">Google Scholar</a> ] [ <a href="https://doi.org/10.1017/S0263574703005642">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/a84f4607b8819b0763d77d32f1224aa1">Scilit</a> ]

Kiang, C.T.; Spowage, A.; Yoong, C.K. Review of control and sensor system of flexible manipulator. J. Intell. Robot. Syst. 2015, 77, 187–213. [ <a href="https://scholar.google.com/scholar_lookup?title=Review+of+control+and+sensor+system+of+flexible+manipulator&amp;author=Kiang,+C.T.&amp;author=Spowage,+A.&amp;author=Yoong,+C.K.&amp;publication_year=2015&amp;journal=J.+Intell.+Robot.+Syst.&amp;volume=77&amp;pages=187%E2%80%93213&amp;doi=10.1007/s10846-014-0071-4">Google Scholar</a> ] [ <a href="https://doi.org/10.1007/s10846-014-0071-4">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/8adb306921b69e991c58e8879e466ad1">Scilit</a> ]

Garcia-Perez, O.; Silva-Navarro, G.; Peza-Solis, J. Flexible-link robots with combined trajectory tracking and vibration control. Appl. Math. Model. 2019, 70, 285–298. [ <a href="https://scholar.google.com/scholar_lookup?title=Flexible-link+robots+with+combined+trajectory+tracking+and+vibration+control&amp;author=Garcia-Perez,+O.&amp;author=Silva-Navarro,+G.&amp;author=Peza-Solis,+J.&amp;publication_year=2019&amp;journal=Appl.+Math.+Model.&amp;volume=70&amp;pages=285%E2%80%93298&amp;doi=10.1016/j.apm.2019.01.035">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.apm.2019.01.035">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/6cba66157b1349f8ccc6873f75e2f149">Scilit</a> ]

Ghasemi, A.H. Slewing and vibration control of a single-link flexible manipulator using filtered feedback linearization. J. Intell. Mater. Syst. Struct. 2017, 28, 2887–2895. [ <a href="https://scholar.google.com/scholar_lookup?title=Slewing+and+vibration+control+of+a+single-link+flexible+manipulator+using+filtered+feedback+linearization&amp;author=Ghasemi,+A.H.&amp;publication_year=2017&amp;journal=J.+Intell.+Mater.+Syst.+Struct.&amp;volume=28&amp;pages=2887%E2%80%932895&amp;doi=10.1177/1045389X17704067">Google Scholar</a> ] [ <a href="https://doi.org/10.1177/1045389X17704067">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/fd69a1a5fd0b9e3d3d3df6bcb9d0541d">Scilit</a> ]

Sun, C.; Gao, H.; He, W.; Yu, Y. Fuzzy neural network control of a flexible robotic manipulator using assumed mode method. IEEE Trans. Neural Netw. Learn. Syst. 2018, 29, 5214–5227. [ <a href="https://scholar.google.com/scholar_lookup?title=Fuzzy+neural+network+control+of+a+flexible+robotic+manipulator+using+assumed+mode+method&amp;author=Sun,+C.&amp;author=Gao,+H.&amp;author=He,+W.&amp;author=Yu,+Y.&amp;publication_year=2018&amp;journal=IEEE+Trans.+Neural+Netw.+Learn.+Syst.&amp;volume=29&amp;pages=5214%E2%80%935227&amp;doi=10.1109/TNNLS.2017.2743103&amp;pmid=29994372">Google Scholar</a> ] [ <a href="https://doi.org/10.1109/TNNLS.2017.2743103">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/de3c3a4acbb064d9d14b553b67eacb5c">Scilit</a> ] [ <a href="https://www.ncbi.nlm.nih.gov/pubmed/29994372">PubMed</a> ]

Ouyang, Y.; He, W.; Li, X.; Liu, J.K.; Li, G. Vibration Control Based on Reinforcement Learning for a Single-link Flexible Robotic Manipulator. IFAC-PapersOnLine 2017, 50, 3476–3481. [ <a href="https://scholar.google.com/scholar_lookup?title=Vibration+Control+Based+on+Reinforcement+Learning+for+a+Single-link+Flexible+Robotic+Manipulator&amp;author=Ouyang,+Y.&amp;author=He,+W.&amp;author=Li,+X.&amp;author=Liu,+J.K.&amp;author=Li,+G.&amp;publication_year=2017&amp;journal=IFAC-PapersOnLine&amp;volume=50&amp;pages=3476%E2%80%933481&amp;doi=10.1016/j.ifacol.2017.08.932">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.ifacol.2017.08.932">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/6a247681c71b83124f943461bd6e8cd2">Scilit</a> ]

Hyde, J.M.; Seering, W.P. Using Input Command Pre-Shaping to Suppress Multiple Mode Vibration; MIT Space Engineering Research Center: Cambridge, MA, USA, 1990. [ <a href="https://scholar.google.com/scholar_lookup?title=Using+Input+Command+Pre-Shaping+to+Suppress+Multiple+Mode+Vibration&amp;author=Hyde,+J.M.&amp;author=Seering,+W.P.&amp;publication_year=1990">Google Scholar</a> ]

Singhose, W.E.; Seering, W.P.; Singer, N.C. Shaping inputs to reduce vibration: A vector diagram approach. In Proceedings of the IEEE International Conference on Robotics and Automation, Cincinnati, OH, USA, 13–18 May 1990; IEEE: Piscataway, NJ, USA, 1990; pp. 922–927. [ <a href="https://scholar.google.com/scholar_lookup?title=Shaping+inputs+to+reduce+vibration:+A+vector+diagram+approach&amp;conference=Proceedings+of+the+IEEE+International+Conference+on+Robotics+and+Automation&amp;author=Singhose,+W.E.&amp;author=Seering,+W.P.&amp;author=Singer,+N.C.&amp;publication_year=1990&amp;pages=922%E2%80%93927">Google Scholar</a> ]

ur Rehman, S.F.; Mohamed, Z.; Husain, A.R.; Jaafar, H.I.; Shaheed, M.H.; Abbasi, M.A. Input shaping with an adaptive scheme for swing control of an underactuated tower crane under payload hoisting and mass variations. Mech. Syst. Signal Process. 2022, 175, 109106. [ <a href="https://scholar.google.com/scholar_lookup?title=Input+shaping+with+an+adaptive+scheme+for+swing+control+of+an+underactuated+tower+crane+under+payload+hoisting+and+mass+variations&amp;author=ur+Rehman,+S.F.&amp;author=Mohamed,+Z.&amp;author=Husain,+A.R.&amp;author=Jaafar,+H.I.&amp;author=Shaheed,+M.H.&amp;author=Abbasi,+M.A.&amp;publication_year=2022&amp;journal=Mech.+Syst.+Signal+Process.&amp;volume=175&amp;pages=109106&amp;doi=10.1016/j.ymssp.2022.109106">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.ymssp.2022.109106">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/2780ffcb0d3f84136bee5792a98a1293">Scilit</a> ]

Maghsoudi, M.J.; Mohamed, Z.; Husain, A.; Tokhi, M. An optimal performance control scheme for a 3D crane. Mech. Syst. Signal Process. 2016, 66, 756–768. [ <a href="https://scholar.google.com/scholar_lookup?title=An+optimal+performance+control+scheme+for+a+3D+crane&amp;author=Maghsoudi,+M.J.&amp;author=Mohamed,+Z.&amp;author=Husain,+A.&amp;author=Tokhi,+M.&amp;publication_year=2016&amp;journal=Mech.+Syst.+Signal+Process.&amp;volume=66&amp;pages=756%E2%80%93768&amp;doi=10.1016/j.ymssp.2015.05.020">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.ymssp.2015.05.020">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/74cc4b738b866affbda451823d91d6b8">Scilit</a> ]

Maghsoudi, M.J.; Mohamed, Z.; Sudin, S.; Buyamin, S.; Jaafar, H.; Ahmad, S. An improved input shaping design for an efficient sway control of a nonlinear 3D overhead crane with friction. Mech. Syst. Signal Process. 2017, 92, 364–378. [ <a href="https://scholar.google.com/scholar_lookup?title=An+improved+input+shaping+design+for+an+efficient+sway+control+of+a+nonlinear+3D+overhead+crane+with+friction&amp;author=Maghsoudi,+M.J.&amp;author=Mohamed,+Z.&amp;author=Sudin,+S.&amp;author=Buyamin,+S.&amp;author=Jaafar,+H.&amp;author=Ahmad,+S.&amp;publication_year=2017&amp;journal=Mech.+Syst.+Signal+Process.&amp;volume=92&amp;pages=364%E2%80%93378&amp;doi=10.1016/j.ymssp.2017.01.036">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.ymssp.2017.01.036">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/3cf1e0c0dd320ccdb0d48448818e2dd2">Scilit</a> ]

Masoud, Z.N.; Alhazza, K.A. Frequency-modulation input shaping control of double-pendulum overhead cranes. J. Dyn. Syst. Meas. Control 2014, 136, 021005. [ <a href="https://scholar.google.com/scholar_lookup?title=Frequency-modulation+input+shaping+control+of+double-pendulum+overhead+cranes&amp;author=Masoud,+Z.N.&amp;author=Alhazza,+K.A.&amp;publication_year=2014&amp;journal=J.+Dyn.+Syst.+Meas.+Control&amp;volume=136&amp;pages=021005&amp;doi=10.1115/1.4025796">Google Scholar</a> ] [ <a href="https://doi.org/10.1115/1.4025796">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/469a19718de50566a07738340e6f4754">Scilit</a> ]

Thomsen, D.K.; Søe-Knudsen, R.; Balling, O.; Zhang, X. Vibration control of industrial robot arms by multi-mode time-varying input shaping. Mech. Mach. Theory 2021, 155, 104072. [ <a href="https://scholar.google.com/scholar_lookup?title=Vibration+control+of+industrial+robot+arms+by+multi-mode+time-varying+input+shaping&amp;author=Thomsen,+D.K.&amp;author=S%C3%B8e-Knudsen,+R.&amp;author=Balling,+O.&amp;author=Zhang,+X.&amp;publication_year=2021&amp;journal=Mech.+Mach.+Theory&amp;volume=155&amp;pages=104072&amp;doi=10.1016/j.mechmachtheory.2020.104072">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.mechmachtheory.2020.104072">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/1775e1364c8c2a7467945710ccef9ca5">Scilit</a> ]

Mishra, A.; Yau, H.T.; Kuo, P.H.; Wang, C.C. Achieving sustainability by identifying the influences of cutting parameters on the carbon emissions of a milling process. Int. J. Adv. Manuf. Technol. 2024, 135, 5409–5427. [ <a href="https://scholar.google.com/scholar_lookup?title=Achieving+sustainability+by+identifying+the+influences+of+cutting+parameters+on+the+carbon+emissions+of+a+milling+process&amp;author=Mishra,+A.&amp;author=Yau,+H.T.&amp;author=Kuo,+P.H.&amp;author=Wang,+C.C.&amp;publication_year=2024&amp;journal=Int.+J.+Adv.+Manuf.+Technol.&amp;volume=135&amp;pages=5409%E2%80%935427&amp;doi=10.1007/s00170-024-14780-5">Google Scholar</a> ] [ <a href="https://doi.org/10.1007/s00170-024-14780-5">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/1ae2ad026979206566703b32ea0d4141">Scilit</a> ]

Peng, T.J.; Kuo, P.H.; Huang, W.C.; Wang, C.C. Nonlinear Dynamic Analysis and Forecasting of Symmetric Aerostatic Cavities Bearing Systems. Int. J. Bifurc. Chaos 2024, 34, 2430008. [ <a href="https://scholar.google.com/scholar_lookup?title=Nonlinear+Dynamic+Analysis+and+Forecasting+of+Symmetric+Aerostatic+Cavities+Bearing+Systems&amp;author=Peng,+T.J.&amp;author=Kuo,+P.H.&amp;author=Huang,+W.C.&amp;author=Wang,+C.C.&amp;publication_year=2024&amp;journal=Int.+J.+Bifurc.+Chaos&amp;volume=34&amp;pages=2430008&amp;doi=10.1142/S0218127424300088">Google Scholar</a> ] [ <a href="https://doi.org/10.1142/S0218127424300088">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/c2c1500304586962c639638f7bb23189">Scilit</a> ]

Abdulrahman, S.M.; Asaad, R.R.; Ahmad, H.B.; Hani, A.A.; Zeebaree, S.R.; Sallow, A.B. Machine Learning in Nonlinear Material Physics. J. Soft Comput. Data Min. 2024, 5, 122–131. [ <a href="https://scholar.google.com/scholar_lookup?title=Machine+Learning+in+Nonlinear+Material+Physics&amp;author=Abdulrahman,+S.M.&amp;author=Asaad,+R.R.&amp;author=Ahmad,+H.B.&amp;author=Hani,+A.A.&amp;author=Zeebaree,+S.R.&amp;author=Sallow,+A.B.&amp;publication_year=2024&amp;journal=J.+Soft+Comput.+Data+Min.&amp;volume=5&amp;pages=122%E2%80%93131&amp;doi=10.30880/jscdm.2024.05.01.010">Google Scholar</a> ] [ <a href="https://doi.org/10.30880/jscdm.2024.05.01.010">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/7add95d2613944efd969a6099714b12a">Scilit</a> ]

Hu, C.; Wu, Z. Model predictive control of switched nonlinear systems using online machine learning. Chem. Eng. Res. Des. 2024, 209, 221–236. [ <a href="https://scholar.google.com/scholar_lookup?title=Model+predictive+control+of+switched+nonlinear+systems+using+online+machine+learning&amp;author=Hu,+C.&amp;author=Wu,+Z.&amp;publication_year=2024&amp;journal=Chem.+Eng.+Res.+Des.&amp;volume=209&amp;pages=221%E2%80%93236&amp;doi=10.1016/j.cherd.2024.08.001">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.cherd.2024.08.001">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/e76682e9169f32b9e737281d1eed4bdd">Scilit</a> ]

Raissi, M.; Perdikaris, P.; Karniadakis, G.E. Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. J. Comput. Phys. 2019, 378, 686–707. [ <a href="https://scholar.google.com/scholar_lookup?title=Physics-informed+neural+networks:+A+deep+learning+framework+for+solving+forward+and+inverse+problems+involving+nonlinear+partial+differential+equations&amp;author=Raissi,+M.&amp;author=Perdikaris,+P.&amp;author=Karniadakis,+G.E.&amp;publication_year=2019&amp;journal=J.+Comput.+Phys.&amp;volume=378&amp;pages=686%E2%80%93707&amp;doi=10.1016/j.jcp.2018.10.045">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.jcp.2018.10.045">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/4fa51788b2e62e98c2deeec567731512">Scilit</a> ]

Pang, G.; Lu, L.; Karniadakis, G.E. fPINNs: Fractional physics-informed neural networks. SIAM J. Sci. Comput. 2019, 41, A2603–A2626. [ <a href="https://scholar.google.com/scholar_lookup?title=fPINNs:+Fractional+physics-informed+neural+networks&amp;author=Pang,+G.&amp;author=Lu,+L.&amp;author=Karniadakis,+G.E.&amp;publication_year=2019&amp;journal=SIAM+J.+Sci.+Comput.&amp;volume=41&amp;pages=A2603%E2%80%93A2626&amp;doi=10.1137/18M1229845">Google Scholar</a> ] [ <a href="https://doi.org/10.1137/18M1229845">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/1671170c00a814308907daadf8f61054">Scilit</a> ]

Li, Z.; Kovachki, N.; Azizzadenesheli, K.; Liu, B.; Bhattacharya, K.; Stuart, A.; Anandkumar, A. Fourier neural operator for parametric partial differential equations. arXiv 2020, arXiv:2010.08895. [ <a href="https://scholar.google.com/scholar_lookup?title=Fourier+neural+operator+for+parametric+partial+differential+equations&amp;author=Li,+Z.&amp;author=Kovachki,+N.&amp;author=Azizzadenesheli,+K.&amp;author=Liu,+B.&amp;author=Bhattacharya,+K.&amp;author=Stuart,+A.&amp;author=Anandkumar,+A.&amp;publication_year=2020&amp;journal=arXiv">Google Scholar</a> ]

Chen, Y.; Koohy, S. Gpt-pinn: Generative pre-trained physics-informed neural networks toward non-intrusive meta-learning of parametric pdes. Finite Elem. Anal. Des. 2024, 228, 104047. [ <a href="https://scholar.google.com/scholar_lookup?title=Gpt-pinn:+Generative+pre-trained+physics-informed+neural+networks+toward+non-intrusive+meta-learning+of+parametric+pdes&amp;author=Chen,+Y.&amp;author=Koohy,+S.&amp;publication_year=2024&amp;journal=Finite+Elem.+Anal.+Des.&amp;volume=228&amp;pages=104047&amp;doi=10.1016/j.finel.2023.104047">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.finel.2023.104047">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/55090c8d09960ff953a8400c3c9fc6f7">Scilit</a> ]

Wang, Y.; Zhong, L. NAS-PINN: Neural architecture search-guided physics-informed neural network for solving PDEs. J. Comput. Phys. 2024, 496, 112603. [ <a href="https://scholar.google.com/scholar_lookup?title=NAS-PINN:+Neural+architecture+search-guided+physics-informed+neural+network+for+solving+PDEs&amp;author=Wang,+Y.&amp;author=Zhong,+L.&amp;publication_year=2024&amp;journal=J.+Comput.+Phys.&amp;volume=496&amp;pages=112603&amp;doi=10.1016/j.jcp.2023.112603">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.jcp.2023.112603">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/8519bc99a68dd5594d44b714dc835f5c">Scilit</a> ]

Bai, J.; Rabczuk, T.; Gupta, A.; Alzubaidi, L.; Gu, Y. A physics-informed neural network technique based on a modified loss function for computational 2D and 3D solid mechanics. Comput. Mech. 2023, 71, 543–562. [ <a href="https://scholar.google.com/scholar_lookup?title=A+physics-informed+neural+network+technique+based+on+a+modified+loss+function+for+computational+2D+and+3D+solid+mechanics&amp;author=Bai,+J.&amp;author=Rabczuk,+T.&amp;author=Gupta,+A.&amp;author=Alzubaidi,+L.&amp;author=Gu,+Y.&amp;publication_year=2023&amp;journal=Comput.+Mech.&amp;volume=71&amp;pages=543%E2%80%93562&amp;doi=10.1007/s00466-022-02252-0">Google Scholar</a> ] [ <a href="https://doi.org/10.1007/s00466-022-02252-0">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/2cd7fc0dd1c2b246afbd1ef2b5d3786e">Scilit</a> ]

Luo, D.; Cai, Z.; Jiang, D.; Peng, H. Research on Parameter Identification Method for Robotic Manipulators Joint Friction Model Based on PINN. In Proceedings of the 2024 IEEE International Conference on Advanced Intelligent Mechatronics (AIM), Boston, MA, USA, 15–18 July 2024; IEEE: Piscataway, NJ, USA, 2024; pp. 948–953. [ <a href="https://scholar.google.com/scholar_lookup?title=Research+on+Parameter+Identification+Method+for+Robotic+Manipulators+Joint+Friction+Model+Based+on+PINN&amp;conference=Proceedings+of+the+2024+IEEE+International+Conference+on+Advanced+Intelligent+Mechatronics+(AIM)&amp;author=Luo,+D.&amp;author=Cai,+Z.&amp;author=Jiang,+D.&amp;author=Peng,+H.&amp;publication_year=2024&amp;pages=948%E2%80%93953">Google Scholar</a> ]

Yang, X.; Du, Y.; Li, L.; Zhou, Z.; Zhang, X. Physics-Informed Neural Network for Model Prediction and Dynamics Parameter Identification of Collaborative Robot Joints. IEEE Robot. Autom. Lett. 2023, 8, 8462–8469. [ <a href="https://scholar.google.com/scholar_lookup?title=Physics-Informed+Neural+Network+for+Model+Prediction+and+Dynamics+Parameter+Identification+of+Collaborative+Robot+Joints&amp;author=Yang,+X.&amp;author=Du,+Y.&amp;author=Li,+L.&amp;author=Zhou,+Z.&amp;author=Zhang,+X.&amp;publication_year=2023&amp;journal=IEEE+Robot.+Autom.+Lett.&amp;volume=8&amp;pages=8462%E2%80%938469&amp;doi=10.1109/LRA.2023.3329620">Google Scholar</a> ] [ <a href="https://doi.org/10.1109/LRA.2023.3329620">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/ce84bfab35442434c230af7b6bb636c7">Scilit</a> ]

Li, W.; Lee, K.M. Physics informed neural network for parameter identification and boundary force estimation of compliant and biomechanical systems. Int. J. Intell. Robot. Appl. 2021, 5, 313–325. [ <a href="https://scholar.google.com/scholar_lookup?title=Physics+informed+neural+network+for+parameter+identification+and+boundary+force+estimation+of+compliant+and+biomechanical+systems&amp;author=Li,+W.&amp;author=Lee,+K.M.&amp;publication_year=2021&amp;journal=Int.+J.+Intell.+Robot.+Appl.&amp;volume=5&amp;pages=313%E2%80%93325&amp;doi=10.1007/s41315-021-00196-x">Google Scholar</a> ] [ <a href="https://doi.org/10.1007/s41315-021-00196-x">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/3bb1492d1d2d4aa173133132f1c6118d">Scilit</a> ]

Nicodemus, J.; Kneifl, J.; Fehr, J.; Unger, B. Physics-informed neural networks-based model predictive control for multi-link manipulators. IFAC-PapersOnLine 2022, 55, 331–336. [ <a href="https://scholar.google.com/scholar_lookup?title=Physics-informed+neural+networks-based+model+predictive+control+for+multi-link+manipulators&amp;author=Nicodemus,+J.&amp;author=Kneifl,+J.&amp;author=Fehr,+J.&amp;author=Unger,+B.&amp;publication_year=2022&amp;journal=IFAC-PapersOnLine&amp;volume=55&amp;pages=331%E2%80%93336&amp;doi=10.1016/j.ifacol.2022.09.117">Google Scholar</a> ] [ <a href="https://doi.org/10.1016/j.ifacol.2022.09.117">CrossRef</a> ] [ <a href="https://www.scilit.com/publications/65b6d119a478433e190bdc5c6f22ca33">Scilit</a> ]
