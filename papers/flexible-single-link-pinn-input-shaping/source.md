# Physics-Informed Neural Network-Based Input Shaping for Vibration Suppression of Flexible Single-Link Robots

## Abstract

The vibration suppression of flexible robotic arms is challenging due to their nonlinear spatiotemporal dynamics. This paper presents a novel physics-informed neural network (PINN)-based input-shaping method for the vibration suppression problem. Through a two-phase training process of a neural network based on a loss function that follows both the physical model constraints and the vibration modal conditions, we identify optimal input-shaping parameters to minimize residual vibration. With the use of powerful computational resources to handle multimode information about the vibration, the PINN-based approach outperforms traditional input-shaping methods in terms of computational efficiency and performance. Extensive simulations are carried out to validate the effectiveness of the method and highlight its potential for complex control tasks in flexible robotic systems.

## 1. Introduction

The application of robotic arms is becoming more prevalent as a consequence of technological advancements and the increasing demands of industrial production [1]. Nevertheless, conventional rigid robotic arms encounter considerable difficulties when attempting to perform intricate operations in complex environments due to the inherent rigidity of their physical structure. These difficulties include restricted flexibility and adaptability, which can result in suboptimal performance or even failure in tasks that require high precision and adaptability. Flexible robotic arms have been proposed as a solution, offering increased adaptability to various complex environments while ensuring operational accuracy [2]. They can deform themselves to navigate around obstacles and conform to different shapes, making them suitable for applications where conventional rigid arms would struggle. These devices are utilized in areas such as flexible spacecraft [3,4], minimally invasive surgery [5,6], and automated manufacturing processes where precision and flexibility are paramount [7]. Despite their advantages, the nonlinear spatiotemporal dynamics of flexible robotic arms introduce significant control challenges, particularly for objectives such as point-to-point motion regulation, endpoint trajectory planning and tracking, and vibration suppression [8]. These challenges necessitate the development of advanced motion-planning and control strategies to fully harness the potential of flexible robotic arms.

Among these challenges, vibration suppression for flexible robotic arms has been extensively studied using various motion-planning and control strategies [8,9]. These methods are crucial as vibrations can significantly impair the performance and precision of flexible robotic systems. Successful feedback strategies such as backstepping control [7], sliding-mode control [10], and filtered feedback linearization [11] allow for real-time adjustments to mitigate unwanted oscillations of the flexible arms. Intelligent control methods such as fuzzy neural networks [12] and reinforcement learning [13] can be leveraged for their ability to learn and adapt to new conditions, offering a robust solution to the vibration suppression problem in flexible robotic arms. Another promising approach to vibration suppression is input shaping, which preemptively modifies control inputs to counteract anticipated vibrations [14,15]. This can be used as a trajectory planner for controllers, making it compatible with other vibration suppression control methods. This method has been successfully applied for controlling the swing of an underactuated tower crane, effectively controlling vibrations under varying payload conditions [16]. Maghsoudi et al. [17,18] presented improved input-shaping techniques using particle swarm optimization for nonlinear 3D crane models, which led to significant reductions in payload sway. The situation becomes more complex when this method is applied to a multimode vibration system. Traditional methods use multiple filters chained in series to address these issues. However, the computational effort required would increase significantly with the number of modes considered. For effective implementation, Masoud and Alhazza [19] proposed a frequency modulation technique to tune the second-mode frequency to an odd multiple of the closed-loop first-mode frequency and solved the problem with the primary input shaper. Thomsen et al. [20] introduced a modified cascaded structure to account for two vibration modes in industrial robot arms.

Recent advances in machine learning, particularly deep neural networks, have provided new insights for solving complex computational problems in physics and engineering. In particular, machine learning methods have demonstrated their versatility and effectiveness in optimizing mechanical processes, predicting system behaviors, and enhancing control strategies [21,22,23,24]. Among these methods, physics-informed neural networks (PINNs) have emerged as a powerful framework for solving partial differential equations (PDEs), which can be used to describe complex spatiotemporal dynamics. By embedding physical laws directly into the neural network training process, PINNs combine data-driven insights with theoretical models. Raissi et al. [25] demonstrated the capability of PINNs in solving both forward and inverse problems by minimizing data and physical residuals. Subsequent developments, such as the fractional PINN developed by Pang et al. [26] and the physics-informed neural operators developed by Li et al. [27], have expanded the applicability of PINNs to more complex domains, including fractional differential equations and high-dimensional PDEs. Continued innovation in this area has enabled PINNs to address a wide range of complex phenomena and problems that could not be efficiently solved by traditional methods [28,29]. In particular, PINNs’ application to mechanical problems has achieved superior performance compared to conventional methods. The work in [30] has shown that PINNs are effective, robust, and accurate in predicting both displacement and stress fields in 2D and 3D solid mechanics. PINNs also demonstrate capabilities in the parameter identification and modeling of various mechanical systems [31,32,33]. Based on the PINN model, model predictive control was proposed in [34] to solve an optimal control problem for multilink manipulators. There have been few attempts to apply the PINN method to the control of flexible mechanical systems. Nevertheless, PINNs’ inherent ability to handle spatiotemporal dynamics and their powerful computational resources for solving PDEs make them a promising method for vibration suppression in flexible robotic systems.

In this paper, we use a PINN as a solver for the input-shaping problem of a flexible single-link robot to achieve vibration suppression. The optimal impulse sequence in the input-shaping scheme is trained using a two-phase network learning approach based on a loss function that incorporates both physical model knowledge and vibration modal information. The key benefits of the proposed method are as follows:

1.Network learning for input shaping: The proposed method leverages efficient neural network techniques and its powerful computational resources to search for optimal input shapers for vibration suppression, with results that outperform conventional methods in complex motion scenarios.2.Multimode vibration suppression: The proposed method enhances the effectiveness of vibration suppression by utilizing a larger number of modes, while its computational burden remains manageable as the number of modes increases.3.Direct feed-forward control design: The optimal impulse sequence and network output can be used directly in feed-forward control algorithms, eliminating the need to solve the system.

The remainder of this paper is organized as follows: In Section 2, we describe the distributed parameter system model of the flexible single-link robot and discuss its motion-planning problem. In Section 3, we detail the proposed PINN-based input command-shaping method. Section 4 outlines how the proposed PINN solutions are applied to design feed-forward control algorithms. Section 5 provides experimental validation, where we test and evaluate the effectiveness of the proposed method through extensive simulations. Finally, we conclude with a summary of our findings in Section 6.

## 2. Problem Formulation

In this paper, we consider a flexible link clamped to a rigid cart moving along the <math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math> -axis of the inertial reference coordinate system <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math> , which is the same model as in [7]. The aim is to drive the cart from point to point while suppressing the vibration of the flexible link as much as possible. The schematic diagram in Figure 1 represents the flexible system considered in this paper. In particular, the following idealizations and simplifications are considered. First, the flexible link is assumed to be uniform and symmetric, with a constant mass density <math display="inline"><semantics>
  <mi>ρ</mi>
</semantics></math> , a uniform cross-sectional area A, and a constant flexural rigidity <math display="inline"><semantics>
  <mrow>
    <mi>E</mi>
    <mi>I</mi>
  </mrow>
</semantics></math> . Second, since the cross-sectional area, A, of the flexible link is small relative to its length, l, we only consider the deflection of the link, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , along the <math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>1</mn>
  </msup>
</semantics></math> -axis of the body coordinate system, <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>1</mn>
    </msup>
  </mrow>
</semantics></math> . The origin of the body coordinate system, <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>1</mn>
    </msup>
  </mrow>
</semantics></math> , is the attachment point between the flexible link and the cart, and the <math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>1</mn>
  </msup>
</semantics></math> -axis of <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>1</mn>
    </msup>
  </mrow>
</semantics></math> is the neutral axis of the undeflected beam. Third, the tip load fixed at the outermost end of the link is simplified as a point with mass <math display="inline"><semantics>
  <msub>
    <mi>m</mi>
    <mi>t</mi>
  </msub>
</semantics></math> and a moment of inertia <math display="inline"><semantics>
  <msub>
    <mi>J</mi>
    <mi>t</mi>
  </msub>
</semantics></math> . The tip load undergoes vibration along with the link, with a displacement <math display="inline"><semantics>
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
</semantics></math> and corresponding angle <math display="inline"><semantics>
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
</semantics></math> . The model of the flexible system can be described by the following PDEs:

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

with the following boundary conditions:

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

where <math display="inline"><semantics>
  <mi>β</mi>
</semantics></math> is the damping factor and <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> is the acceleration of the cart. In this formulation, we define <math display="inline"><semantics>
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
</semantics></math> as the derivative with respect to time t and <math display="inline"><semantics>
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
</semantics></math> as the derivative with respect to position x. The variable with the subscript c denotes <math display="inline"><semantics>
  <mrow>
    <mi>x</mi>
    <mo>=</mo>
    <mn>0</mn>
  </mrow>
</semantics></math> (e.g., <math display="inline"><semantics>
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
</semantics></math> ), and the variable with the subscript t denotes <math display="inline"><semantics>
  <mrow>
    <mi>x</mi>
    <mo>=</mo>
    <mi>l</mi>
  </mrow>
</semantics></math> (e.g., <math display="inline"><semantics>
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
</semantics></math> ). For model (1), we can define the linear stiffness operator <math display="inline"><semantics>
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
</semantics></math> and the linear damping operator <math display="inline"><semantics>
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
</semantics></math> , which represent the effects of stiffness and damping on the system’s deflection, respectively. These operators ensure that the dynamic behavior of the flexible system is accurately captured.

Figure 1. System model.

Specifically, the motion-planning problem is to set the acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , of the cart for a given translational motion task while suppressing the deflection of the link, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , as much as possible. We will present a PINN-based input-shaping method to solve this problem in the next section.

## 3. PINN-Based Input-Shaping Method

The framework for the PINN-based input-shaping technique is illustrated in Figure 2. A neural network is constructed to approximate the vibration deflection, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> . An input shaper is used to generate the motion curve of acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , through a set of trainable impulses. The network parameters and the impulses are trained according to a loss function based on the physical model of the system, along with the modal coefficients of the vibration. In this manner, optimal network parameters and impulses are sought to suppress the vibration while satisfying the physical constraints. For effective learning, a two-phase training strategy is utilized. The details of the method are introduced as follows.

Figure 2. Framework for the proposed PINN-based input-shaping technique.

### 3.1. PINN Structure

We use a PINN as a network solver for the motion-planning problem. The neural network used in this PINN solver is a fully connected neural network, <math display="inline"><semantics>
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
</semantics></math> , which takes the position x and the time t as inputs and returns <math display="inline"><semantics>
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
</semantics></math> as an approximation for <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> as follows:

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

where <math display="inline"><semantics>
  <msup>
    <mi mathvariant="script">N</mi>
    <mn>0</mn>
  </msup>
</semantics></math> is the input to the network, <math display="inline"><semantics>
  <msup>
    <mi mathvariant="script">N</mi>
    <mi>m</mi>
  </msup>
</semantics></math> is the output of the m-th layer, and <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> is the output of the network. <math display="inline"><semantics>
  <mi>σ</mi>
</semantics></math> is a given nonlinear activation function. <math display="inline"><semantics>
  <msup>
    <mi>W</mi>
    <mi>m</mi>
  </msup>
</semantics></math> and <math display="inline"><semantics>
  <msup>
    <mi>b</mi>
    <mi>m</mi>
  </msup>
</semantics></math> are denoted as the weight matrix and bias vector in the m-th layer. These parameters are rearranged into a parameter vector <math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math> . The network input in this design is the concatenation of the spatial coordinate x and the temporal coordinate t, forming a two-dimensional vector. This vector is processed through the hidden layers and passed to the output layer to produce the final scalar output, <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> , which represents an estimation of the deflection <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> .

The loss function, <math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math> , of the neural network should account for the performance of vibration suppression while satisfying the physical model constraints. It is a weighted sum of two indices:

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

where <math display="inline"><semantics>
  <mi>λ</mi>
</semantics></math> is the weight term. The index <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>vs</mi>
  </msub>
</semantics></math> evaluates the performance of vibrational suppression. It is a functional of the deflection <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , which will be formulated in part C of this section. The index <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PINN</mi>
  </msub>
</semantics></math> primarily incorporates the PDE model constraints. Specifically, it consists of the internal loss, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PDE</mi>
  </msub>
</semantics></math> , and the boundary condition loss, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>BC</mi>
  </msub>
</semantics></math> .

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
</semantics></math> represents the sum of the residuals of the PDEs given in Equation (1), calculated using the approximated state <math display="inline"><semantics>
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
</semantics></math> at the collocation points.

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

where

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

The boundary condition loss also consists of two parts: the residuals from the two boundary restrictions given in Equation (2) at the collocation points.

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

where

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

The collocation points are uniformly distributed across the spatiotemporal domain <math display="inline"><semantics>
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
</semantics></math> , where T denotes the terminal time of the operation. During the training phase, <math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>r</mi>
  </msub>
</semantics></math> and <math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>t</mi>
  </msub>
</semantics></math> represent the number of collocation points used to evaluate the residuals of the PDEs, while <math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>b</mi>
  </msub>
</semantics></math> denotes the number of collocation points applied to enforce the boundary conditions. The sets <math display="inline"><semantics>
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
</semantics></math> , <math display="inline"><semantics>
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
</semantics></math> , and <math display="inline"><semantics>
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
</semantics></math> represent the training points for the PDEs given in Equation (1) and the boundary conditions given in Equation (2), respectively.

In the PINN solver, the network parameter <math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math> and the acceleration <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> are the unknown variables that must be learned during the training phase by minimizing the loss function <math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math> .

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

However, this is not easily solved because the unknown acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , is a continuous function of time. The conventional gradient descent method cannot be directly applied to find the minimum in this infinite-dimensional setting. To enable feasible optimization, we introduce the input-shaping technique in the next part to simplify the problem.

### 3.2. Input-Shaping Technique

The main idea behind the input-shaping technique is to plan an object’s motion by fine-tuning a given motion using a sequence of command impulses. In the input-shaping technique, the motion typically does not need to be pre-specified. The input impulse can be designed independently of a specific motion. However, this approach is only effective for simple motion tasks. When the motion function becomes complex, especially with high nonlinearity, the system dynamics can be significantly affected. In such cases, pre-specifying the motion and incorporating it into the design process is a better strategy to achieve optimal performance. Thus, in our design, we pre-specified the motion. In our flexible system, the cart’s acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , is determined by convolving a predefined acceleration profile, <math display="inline"><semantics>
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
</semantics></math> , with a command signal, <math display="inline"><semantics>
  <mrow>
    <mi>u</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> .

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

The command signal, <math display="inline"><semantics>
  <mrow>
    <mi>u</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , is characterized by a sequence of impulses, <math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">u</mi>
    <mo>=</mo>
    <mrow>
      <mo fence="true" stretchy="true">[</mo><mi mathvariant="bold-italic">A</mi>
      <mo>,</mo>
      <mi mathvariant="bold-italic">τ</mi>
    <mo fence="true" stretchy="true">]</mo></mrow>
  </mrow>
</semantics></math> , where <math display="inline"><semantics>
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
</semantics></math> represents the vector of specific impulse amplitudes, and <math display="inline"><semantics>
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
</semantics></math> represents the vector of the delay intervals corresponding to these impulses. The sequence of impulses, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , is chosen to ensure that the cumulative residual vibrations from each impulse cancel each other out, resulting in a reference motion that deviates slightly from the initial motion but does not generate residual vibrations in the system.

In conventional input command-shaping techniques, calculating the command sequence, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , requires knowledge of the system’s natural frequency, <math display="inline"><semantics>
  <msub>
    <mi>ω</mi>
    <mi>n</mi>
  </msub>
</semantics></math> , and damping ratio, <math display="inline"><semantics>
  <mi>ζ</mi>
</semantics></math> . For instance, common input shapers, such as the zero vibration (ZV) shaper and the zero vibration derivative (ZVD) shaper, may use the frequency of the system’s first mode as <math display="inline"><semantics>
  <msub>
    <mi>ω</mi>
    <mi>n</mi>
  </msub>
</semantics></math> to calculate the impulse sequence as follows:

### 3.2.1. ZV Shaper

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

### 3.2.2. ZVD Shaper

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

where <math display="inline"><semantics>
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
</semantics></math> and <math display="inline"><semantics>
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
</semantics></math> .

However, in the case of multimode systems, deriving a general analytical solution becomes challenging due to the need to satisfy multiple constraint conditions [14].

The computational burden can be transferred to the PINN framework proposed above. The shaped acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , defined by an unknown impulse command, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , is fed into the network. The unknown impulse command, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , is modeled as a set of learnable parameters within the PINN framework. Since it is a finite-dimensional vector, it is possible to search for its optimum using the conventional gradient descent method.

### 3.3. Modal-Based Loss Function

The design of the loss functional, <math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math> , based on the deflection, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , can significantly affect both the speed and the outcome of network training. Especially for the vibration deflection, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , designing the loss functional becomes more challenging as it is a continuous function defined over the spatiotemporal domain. To design a functional that directly extracts the information from a continuous function, the absolute or quadratic regulation area of the function can be used. Also, the maximal amplitude of the function could also be used. However, to design a functional that better supports network learning, we utilize modal information as the foundation for its construction. The complexity is reduced by using modal analysis, a method commonly employed to study the dynamic behavior of vibrations. The modal analysis method decomposes the vibration response into a series of modes, leveraging their orthogonality properties to simplify complex vibration problems into manageable components. Then, by considering a sufficient number of these components, we can extract the primary dynamical characteristics of the vibration. Since this modal information represents the dominant dynamics of the system, it guides the network to learn within the system’s dominant subspace.

For the flexible system under consideration, the deflection state, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , can be expressed as a linear combination of mode shapes using a modal basis.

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

where <math display="inline"><semantics>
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
</semantics></math> is the spatial basis function and <math display="inline"><semantics>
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
</semantics></math> is the projection of the state <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> onto the corresponding basis function.

In the modal analysis method, the spatial basis function, <math display="inline"><semantics>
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
</semantics></math> , is called the mode shape and is chosen to be the eigenvector of the system’s stiffness operator. It can be obtained by solving the following eigenvalue problem associated with the system’s PDEs:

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

with the following boundary conditions:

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

where <math display="inline"><semantics>
  <msub>
    <mi>λ</mi>
    <mi>i</mi>
  </msub>
</semantics></math> is the eigenvalue. The general solution for the mode shape, <math display="inline"><semantics>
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
</semantics></math> , is given by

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

where <math display="inline"><semantics>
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
</semantics></math> , and A, B, C, and D are the constants to be determined.

To solve for the eigenvalues <math display="inline"><semantics>
  <msub>
    <mi>λ</mi>
    <mi>i</mi>
  </msub>
</semantics></math> , the general solution is substituted into the eigenvalue problem given in Equations (15) and (16). This results in a nonlinear characteristic equation, the roots of which are the eigenvalues. The numerical solutions of the preceding eigenvalues, <math display="inline"><semantics>
  <msub>
    <mi>λ</mi>
    <mi>i</mi>
  </msub>
</semantics></math> , for our system are given by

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

The mode shape, <math display="inline"><semantics>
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
</semantics></math> , can be calculated accordingly, as illustrated in Figure 3.

Figure 3. Mode shapes: (a) <math display="inline"><semantics>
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
</semantics></math> , (b) <math display="inline"><semantics>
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
</semantics></math> , (c) <math display="inline"><semantics>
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
</semantics></math> , and (d) <math display="inline"><semantics>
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
</semantics></math> .

Each mode’s contribution to the overall response is weighted by the corresponding projection coefficient, <math display="inline"><semantics>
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
</semantics></math> , whose dynamics are given by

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

where <math display="inline"><semantics>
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
</semantics></math> is the natural frequency of the i-th mode. The projection coefficient, <math display="inline"><semantics>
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
</semantics></math> , on the mode with a larger eigenvalue decays more quickly. After an extremely short time, only the <math display="inline"><semantics>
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
</semantics></math> corresponding to modes with smaller eigenvalues will remain, representing the dominant dynamics of the system. Thus, we can truncate the expansion of the state, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , into its first few modes.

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

where <math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>modal</mi>
  </msub>
</semantics></math> is the number of modes chosen to be sufficient for the approximation. The main information about the system dynamics is now encapsulated in the <math display="inline"><semantics>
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
</semantics></math> of the first few modes. The projection coefficient, <math display="inline"><semantics>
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
</semantics></math> , is the projection of the response, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , onto the modal shape function, <math display="inline"><semantics>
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
</semantics></math> , which can be approximately calculated using a sufficiently large number of discrete points of the estimated state, <math display="inline"><semantics>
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
</semantics></math> .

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

We discretize the spatial coordinate x into discrete positions <math display="inline"><semantics>
  <msub>
    <mi>x</mi>
    <mi>j</mi>
  </msub>
</semantics></math> with an equally spaced partition in the above equation, where Z denotes the number of discrete points.

Now, we can design the loss function, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mrow>
      <mi>v</mi>
      <mi>s</mi>
    </mrow>
  </msub>
</semantics></math> , based on the dominant vibration modal information, <math display="inline"><semantics>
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
</semantics></math> . In order to achieve maximal vibration suppression, we require that the modal coefficient, <math display="inline"><semantics>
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
</semantics></math> , be as close to zero as possible. If only one mode is considered, the loss function can be designed as follows:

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

where we sample the modal coefficient error at discrete times, with <math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>T</mi>
  </msub>
</semantics></math> representing the number of sample times. The loss function can easily be extended to consider more modes through a weighted sum of different modal losses.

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

where <math display="inline"><semantics>
  <msub>
    <mi>γ</mi>
    <mi>i</mi>
  </msub>
</semantics></math> is the scalar weight of the i-th mode.

This extension allows us to directly solve for the input-shaping command in a multimode scenario if we use it as a functional of the deflection state, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , to evaluate the vibration level of the system, where <math display="inline"><semantics>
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
</semantics></math> . As it represents the dominant vibration modal information about the flexible dynamics, it can guide the network training toward a dominant coefficient space where the flexible dynamics can be accurately approximated and the motion can be appropriately determined.

In this multimode scenario with <math display="inline"><semantics>
  <msub>
    <mi>N</mi>
    <mi>modal</mi>
  </msub>
</semantics></math> modes, the number of impulses in the input-shaping command, <math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">u</mi>
    <mo>=</mo>
    <mrow>
      <mo fence="true" stretchy="true">[</mo><mi mathvariant="bold-italic">A</mi>
      <mo>,</mo>
      <mi mathvariant="bold-italic">τ</mi>
    <mo fence="true" stretchy="true">]</mo></mrow>
  </mrow>
</semantics></math> , can be selected as <math display="inline"><semantics>
  <mrow>
    <mn>2</mn>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>+</mo>
    <mn>1</mn>
  </mrow>
</semantics></math> [14].

### 3.4. Two-Phase Training

In the proposed PINN solver, there are two classes of trainable parameters: the network parameters, <math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math> , and the impulse command, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> . The network parameters, <math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math> , are primarily trained to satisfy the governing PDE constraints, while the impulse command, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , is designed for vibration suppression. It is difficult for them to be trained simultaneously for a composition with two targets. For effective training, we propose a two-phase strategy to decompose the parameter learning process into a coarse-tuning phase and a fine-tuning phase for the composite target.

Coarse-Tuning Phase: Network Parameter Selection

In the coarse-tuning phase, we focus on determining the network parameters for the flexible system represented by PDEs. During this phase, only the physical model constraints are considered.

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

In this phase, the impulse command, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , is given and fixed. Starting from the randomly initialized network parameters, <math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mn>0</mn>
  </msubsup>
</semantics></math> , we employ gradient-based optimization to find an optimal set of values, <math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mrow>
      <mo>*</mo>
      <mo>′</mo>
    </mrow>
  </msubsup>
</semantics></math> , that minimize the system model loss function, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>PINN</mi>
  </msub>
</semantics></math> . During each iteration k, the parameters are updated as follows:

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

To enhance training efficiency and convergence, a StepLR learning rate scheduler is employed. This scheduler decays the learning rate by a factor of <math display="inline"><semantics>
  <mi>γ</mi>
</semantics></math> every s epochs, following the rule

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

where <math display="inline"><semantics>
  <msub>
    <mi>η</mi>
    <mn>0</mn>
  </msub>
</semantics></math> is the initial learning rate and s denotes the number of epochs after which the learning rate is decayed by a factor of <math display="inline"><semantics>
  <mi>γ</mi>
</semantics></math> .

These learned network parameters are crucial for effectively addressing the dynamics of the PDEs and serve as a foundation for subsequent vibration suppression optimization.

Fine-Tuning Phase: Learning Optimal Impulse Command

In the second phase, we utilize the established network structure, <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> , with the learned network parameters <math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mrow>
      <mo>*</mo>
      <mo>′</mo>
    </mrow>
  </msubsup>
</semantics></math> and enhance it by introducing input-shaping commands, <math display="inline"><semantics>
  <mrow>
    <mi mathvariant="bold-italic">u</mi>
    <mo>=</mo>
    <mo>[</mo>
    <mi mathvariant="bold-italic">A</mi>
    <mo>,</mo>
    <mi mathvariant="bold-italic">τ</mi>
    <mo>]</mo>
  </mrow>
</semantics></math> , as trainable parameters within the neural network. This phase involves minimizing a composite loss function, <math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math> , which consists of both the system model residuals and additional vibration modal residuals.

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

The weights, <math display="inline"><semantics>
  <mi>λ</mi>
</semantics></math> , in the compound loss function, <math display="inline"><semantics>
  <mi mathvariant="script">L</mi>
</semantics></math> , are adjusted to prioritize the vibration suppression performance. The exact values of these weights are chosen based on observations from initial training runs, aiming to minimize residual vibrations as effectively as possible while maintaining model accuracy (i.e., ensuring the model constraints are satisfied). In this fine-tuning phase, the network parameters, <math display="inline"><semantics>
  <msub>
    <mi>θ</mi>
    <mi>w</mi>
  </msub>
</semantics></math> , are initialized to the optimal values, <math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mrow>
      <mo>*</mo>
      <mo>′</mo>
    </mrow>
  </msubsup>
</semantics></math> , obtained in the first phase, and the impulse command, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , is initialized to the values used in the first phase. They are updated simultaneously according to the following rule:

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

The learning rate, <math display="inline"><semantics>
  <msup>
    <mi>η</mi>
    <mrow>
      <mo>(</mo>
      <mi>k</mi>
      <mo>)</mo>
    </mrow>
  </msup>
</semantics></math> , decays according to the same rule as described in Equation (26).Ultimately, the training yields an optimized control solution, <math display="inline"><semantics>
  <msup>
    <mrow>
      <mi mathvariant="bold-italic">u</mi>
    </mrow>
    <mo>*</mo>
  </msup>
</semantics></math> , and a corresponding improved system response, <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> , with network parameters <math display="inline"><semantics>
  <msubsup>
    <mi>θ</mi>
    <mi>w</mi>
    <mo>*</mo>
  </msubsup>
</semantics></math> , thus achieving an effective balance between accurately modeling system dynamics and mitigating undesirable vibrations.

## 4. Feed-Forward Control

The proposed PINN solver provides a planned motion <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , which can be used as a reference trajectory for the controller. It also offers an estimated state to facilitate control design.

In this flexible link system, the cart with the drive unit is modeled as a rigid body with mass <math display="inline"><semantics>
  <msub>
    <mi>m</mi>
    <mi>c</mi>
  </msub>
</semantics></math> , capable of translational motion along the <math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math> -axis of the inertial reference coordinate system <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math> . The force, <math display="inline"><semantics>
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
</semantics></math> , acting on the cart in the direction of the <math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math> -axis of <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math> serves as the control input. Müller et al. [7] proposed a feed-forward control algorithm to calculate the force, <math display="inline"><semantics>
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
</semantics></math> , acting on the cart as follows:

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

This feed-forward control algorithm requires knowledge of the cart’s acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , the beam deflection, <math display="inline"><semantics>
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
</semantics></math> , and its derivatives. In conventional methods, the acceleration is a pre-prescribed reference trajectory, while the deflection and its derivatives are estimated using the flexible system model. Finite-difference or finite-element methods are commonly employed for these estimations.

An advantage of the proposed PINN method is that the knowledge required for the controller can be directly obtained from the network’s learning results. By leveraging the input-shaping commands, <math display="inline"><semantics>
  <mi mathvariant="bold-italic">u</mi>
</semantics></math> , learned during the second phase of neural network training, the cart’s acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , can be computed using convolution methods, as described in Equation (11). Additionally, the output of the neural network, <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> , is an appropriate estimation of the deflection. Consequently, <math display="inline"><semantics>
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
</semantics></math> and <math display="inline"><semantics>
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
</semantics></math> can be directly computed from the network’s output, <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> . Compared to conventional methods, our approach uses the PINN results to directly compute the control signal. This simplifies the process by leveraging the neural network’s ability to learn the underlying physics and dynamics, thereby reducing the reliance on state estimation through complex system discretization methods.

## 5. Simulation Results

In this simulation, we evaluate the vibration suppression performance of the proposed PINN method when the flexible system is in motion. We first compare the proposed PINN method, considering a single mode, with the traditional ZV and ZVD methods to demonstrate its efficiency. Next, the proposed PINN method is extended to incorporate multiple modes, and the effects of the multimode approach are analyzed. Finally, the PINN-based feed-forward control design is tested through experiments.

In our simulation experiments, the parameters for the flexible beam are given as follows: <math display="inline"><semantics>
  <mrow>
    <mi>l</mi>
    <mo>=</mo>
    <mn>1.9</mn>
    <mspace width="0.166667em"></mspace>
    <mi mathvariant="normal">m</mi>
  </mrow>
</semantics></math> , <math display="inline"><semantics>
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
</semantics></math> , <math display="inline"><semantics>
  <mrow>
    <mi>E</mi>
    <mi>I</mi>
    <mo>=</mo>
    <mn>10</mn>
    <mspace width="0.166667em"></mspace>
    <mi>Nm</mi>
  </mrow>
</semantics></math> , <math display="inline"><semantics>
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
</semantics></math> , <math display="inline"><semantics>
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
</semantics></math> , <math display="inline"><semantics>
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
</semantics></math> , and <math display="inline"><semantics>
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
</semantics></math> . The simulation model and these system parameters are based on real-world applications and experimental data [7]. The cart moves along the <math display="inline"><semantics>
  <msup>
    <mi>x</mi>
    <mn>0</mn>
  </msup>
</semantics></math> -axis of the inertial reference coordinate system, <math display="inline"><semantics>
  <mrow>
    <mi>C</mi>
    <msup>
      <mi>S</mi>
      <mn>0</mn>
    </msup>
  </mrow>
</semantics></math> , with a pre-planned acceleration, <math display="inline"><semantics>
  <msub>
    <mi>a</mi>
    <mn>0</mn>
  </msub>
</semantics></math> , given as follows:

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

The cart moves forward to the terminal with an acceleration phase of <math display="inline"><semantics>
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
</semantics></math> and a deceleration phase of <math display="inline"><semantics>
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
</semantics></math> and then returns to the origin in a similar manner. According to this setting, the cart returns to the origin at time <math display="inline"><semantics>
  <mrow>
    <mi>t</mi>
    <mo>=</mo>
    <mn>7</mn>
    <mspace width="4.pt"></mspace>
    <mi mathvariant="normal">s</mi>
  </mrow>
</semantics></math> .

We propose two indices to evaluate the vibration suppression performance of the flexible system. The first is the maximum residual vibration, defined as the maximum absolute value of the vibrations at the top of the flexible link after the cart returns to the origin.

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

where <math display="inline"><semantics>
  <msub>
    <mi>t</mi>
    <mi>end</mi>
  </msub>
</semantics></math> denotes the time at which the cart returns to the origin, and <math display="inline"><semantics>
  <mrow>
    <mi>T</mi>
    <mo>=</mo>
    <mn>10</mn>
    <mspace width="4.pt"></mspace>
    <mi mathvariant="normal">s</mi>
  </mrow>
</semantics></math> is the final time considered for the evaluation. The second index is the total residual vibration, calculated as the sum of the absolute values of the vibrations along the entire beam after the cart returns to the origin.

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

The PINN design in the experiment employs a network with five hidden layers, each containing 50 neurons, and an output layer with a single neuron. The hyperbolic tangent (tanh) activation function is used in the hidden layers. Network parameters are updated using the two-phase training scheme, following the proposed update rule, with an initial learning rate of <math display="inline"><semantics>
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
</semantics></math> .

### 5.1. Input Shaping on Single Mode

In the first part of the simulation, only the first vibration mode is considered for the input-shaping design. A comparison is conducted between the conventional ZV and ZVD methods and the proposed PINN method.

In the design of the proposed PINN method, the modal loss function with the first mode, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <msub>
      <mi>modal</mi>
      <mn>1</mn>
    </msub>
  </msub>
</semantics></math> , is constructed as shown in Equation (22) using the network output. A specific number of discrete spatiotemporal points, <math display="inline"><semantics>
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
</semantics></math> , are sampled for its estimation. The x-sampling points are equidistant, with <math display="inline"><semantics>
  <mrow>
    <mi>Z</mi>
    <mo>=</mo>
    <mn>100</mn>
  </mrow>
</semantics></math> points distributed over the range <math display="inline"><semantics>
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
</semantics></math> . The t-sampling points are randomly selected, with <math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>T</mi>
    </msub>
    <mo>=</mo>
    <mn>20</mn>
  </mrow>
</semantics></math> points within the interval <math display="inline"><semantics>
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
</semantics></math> , to capture the characteristics of the first mode when the cart returns to the origin. The input-shaping impulses for the first mode, using the conventional ZV and ZVD shapers (involving two and three pulses, respectively), are calculated using Equations (12) and (13). The solutions of different input-shaping methods are illustrated in Figure 4, where the impulses, the shaped acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , and the corresponding displacement of the cart for the ZV shaper, ZVD shaper, and proposed PINN method are presented, respectively. The spatiotemporal vibration results, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , for different motions are shown in Figure 5. For a better comparison, the tip vibrations of the flexible robotic arm over time for different motions are plotted on the same graph.

Figure 4. (a) Impulses of input shaper: (left) ZV, (middle) ZVD, and (right) PINN. (b) Planned accelerations of cart: (left) ZV, (middle) ZVD, and (right) PINN. (c) Planned trajectories of cart: (left) ZV, (middle) ZVD, and (right) PINN.

Figure 5. Comparison of deflections for different motions. (a) Spatiotemporal deflection function, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> : (left) no input shaper, (middle left) ZV, (middle right) ZVD, and (right) PINN. (b) Deflection at the tip of the beam: (left) no input shaper, (middle left) ZV, (middle right) ZVD, and (right) PINN.

Compared to the unshaped motion, all three input shapers demonstrate the ability to suppress vibrations to some extent. The overall performance is evaluated using the maximum residual vibration index, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">R</mi>
    <mi>max</mi>
  </msub>
</semantics></math> , and the total residual vibration index, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">R</mi>
    <mi>total</mi>
  </msub>
</semantics></math> , with their values presented in Table 1. Although all the shapers demonstrated vibration reduction effects, the proposed PINN shaper achieved the best performance in both indices.

Table 1. Comparison of maximum and total residual vibration for ZV, ZVD, and PINN solutions.

It is worth noting that if we calculate the modal loss function of the first mode for all the shapers, as shown in Table 2, their values are approximately equal. This indicates that all the shapers designed based on the first mode of vibration are equally effective in reducing this mode. However, while the conventional ZV and ZVD methods focus on the first mode and neglect other modes, the proposed PINN method is prone to finding an overall vibration suppression result with minimal first-mode vibration. Thus, in the overall performance evaluation, the proposed PINN method outperforms the conventional methods, even when all of them are based on the first mode.

Table 2. Modal loss, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <mi>modal</mi>
  </msub>
</semantics></math> , of the first mode for ZV, ZVD, and PINN solutions.

### 5.2. Input Shaping on Multiple Modes

The overall performance of the proposed PINN method can be further enhanced by incorporating additional vibration modes into the loss function. We tested the method with multiple modes, ranging from <math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>1</mn>
  </mrow>
</semantics></math> to <math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>10</mn>
  </mrow>
</semantics></math> , across a total of 10 sessions. The number of impulses was <math display="inline"><semantics>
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
</semantics></math> , respectively, for sessions with <math display="inline"><semantics>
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
</semantics></math> . For the modal loss function of multiple modes, the weight, <math display="inline"><semantics>
  <msub>
    <mi>γ</mi>
    <mi>i</mi>
  </msub>
</semantics></math> , was set to 1, meaning no additional weight factor was applied. For each specific mode i, the modal loss function, <math display="inline"><semantics>
  <msub>
    <mi mathvariant="script">L</mi>
    <msub>
      <mi>modal</mi>
      <mi>i</mi>
    </msub>
  </msub>
</semantics></math> , was sampled in the same manner as in the single-mode case. The trained impulses in the sessions with <math display="inline"><semantics>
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
</semantics></math> , along with the corresponding shaped accelerations and displacements of the cart, are shown in Figure 6.

Figure 6. Impulse (a), acceleration (b), and trajectory (c) of the cart using the PINN-based input shaper for 1, 2, 5, and 9 modes. Each subfigure corresponds to a different mode configuration, as labeled. (a) Impulses of input shaper: (left) 1 mode, (middle-left) 2 modes, (middle-right) 5 modes, and (right) 9 modes. (b) Planned accelerations of cart: (left) 1 mode, (middle-left) 2 modes, (middle-right) 5 modes, and (right) 9 modes. (c) Planned trajectories of cart: (left) 1 mode, (middle-left) 2 modes, (middle-right) 5 modes, and (right) 9 modes.

Figure 7 shows their spatiotemporal vibration results and, in particular, the vibrations at the tip. The performances are evaluated using the residual vibration indices presented in Table 3. As the number of modes considered increases, along with the corresponding quantity of impulses, the proposed PINN method is capable of planning smoother motions to decrease the overall residual vibration. It achieves a minimum–maximum residual vibration of approximately <math display="inline"><semantics>
  <mrow>
    <mn>0.0008</mn>
    <mspace width="0.166667em"></mspace>
    <mi mathvariant="normal">m</mi>
  </mrow>
</semantics></math> after the eighth session, beyond which further reduction is not observed. The downward trends of both vibration indices are clearly visible in Figure 8 and Figure 9.

Figure 7. Deflections of PINN solutions for 1, 2, 5, and 9 modes. (a) Spatiotemporal deflection function, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> : (left) 1 mode, (middle-left) 2 modes, (middle-right) 5 modes, and (right) 9 modes. (b) Deflection at the tip of the beam: (left) 1 mode, (middle-left) 2 modes, (middle-right) 5 modes, and (right) 9 modes.

Table 3. Maximum and total residual vibration for different numbers of modes.

Figure 8. Maximum residual vibration for different numbers of modes.

Figure 9. Total residual vibration for different numbers of modes.

In the case of multiple modes, calculating the pulse using traditional methods becomes significantly more complex. As highlighted in [14], calculating the input-shaping parameters for multimode systems requires solving an increasing number of equations to satisfy the constraints for all modes. This complexity grows exponentially with the number of modes, making it impractical for implementation in high-order systems. Due to these computational challenges, we did not perform a direct comparison between the traditional methods and the proposed PINN-based input shaper under multimode conditions. However, these challenges with traditional methods highlight the advantage of the proposed PINN approach, which remains both effective and computationally feasible in multimode scenarios.

Overall, these results confirm the superior performance of the PINN-based input-shaping technique in reducing residual vibrations both at the tip and along the entire link. While the conventional ZV and ZVD designs are limited to using a single mode, the proposed PINN method can readily incorporate multiple modes to achieve substantial vibration suppression. This demonstrates the flexibility and efficiency of the PINN framework in addressing input-shaping problems for practical applications.

### 5.3. Feed-Forward Controller Design

The PINN results can be directly applied to the feed-forward controller design given in Equation (29). We used the optimal results of the PINN method with <math display="inline"><semantics>
  <mrow>
    <msub>
      <mi>N</mi>
      <mi>modal</mi>
    </msub>
    <mo>=</mo>
    <mn>10</mn>
  </mrow>
</semantics></math> for the control algorithm in this experiment. The acceleration, <math display="inline"><semantics>
  <mrow>
    <mi>a</mi>
    <mo>(</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> , shaped by the trained impulses was used as the reference motion. The partial derivatives of the vibration, <math display="inline"><semantics>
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
</semantics></math> and <math display="inline"><semantics>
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
</semantics></math> , were calculated from the network output, <math display="inline"><semantics>
  <msub>
    <mi>w</mi>
    <mi>NN</mi>
  </msub>
</semantics></math> . Figure 10 illustrates the calculated <math display="inline"><semantics>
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
</semantics></math> , which shows the evolution of the control force applied to the cart.

Figure 10. Feed-forward controller, <math display="inline"><semantics>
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
</semantics></math> .

The resulting vibration of the flexible system is shown in Figure 11. It is observed that both the spatiotemporal vibration and the tip vibration are significantly suppressed after the cart completes its movement and returns to the origin. The PINN-based input shaper can be used alongside other controllers, taking on the role of a reference trajectory planner and state estimator, which will be addressed in future work.

Figure 11. Deflection response with the feed-forward controller for Mode 10. (a) Spatiotemporal deflection function, <math display="inline"><semantics>
  <mrow>
    <mi>w</mi>
    <mo>(</mo>
    <mi>x</mi>
    <mo>,</mo>
    <mi>t</mi>
    <mo>)</mo>
  </mrow>
</semantics></math> ; (b) deflection at the tip.

## 6. Conclusions

In this study, we applied a physics-informed neural network (PINN) to solve for the optimal impulses in the input shaper, achieving effective vibration suppression in a flexible single-link beam. By constructing the loss function based on the physical constraints of the system and the modal information of the vibration deflection, the neural network was able to search for the optimal impulse sequence, which was then convolved with the pre-set accelerator to produce planned motion for the cart. With the powerful computational resources of the neural network and the flexibility to extend the loss function to account for multiple modes in our proposed method, the PINN-based input-shaping approach demonstrates significant vibration suppression. In our simulation experiments of the flexible single-link robot system with a complex motion tasks, the proposed PINN method outperformed the conventional ZV and ZVD methods in both single-mode and multimode scenarios. We also discussed the potential of utilizing the proposed PINN-based input shaper as a motion planner and state estimator for control design. The efficiency and applicability of the proposed method make it a promising approach for vibration suppression in flexible systems with complex operational tasks.

## Author Contributions

Writing—original draft, T.L.; writing—review and editing, T.X. All authors have read and agreed to the published version of the manuscript.

## Funding

This research was partially funded by the National Natural Science Foundation of China (No: 61703444) and the Science and Technology Planning Project of Guangdong Province, China (No: 2021B1212040017).

## Data Availability Statement

The original contributions presented in this study are included in this article; further inquiries can be directed to the corresponding author.

## Conflicts of Interest

The authors declare no conflicts of interest.

## References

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
