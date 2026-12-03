# Vibration Free Flexible Object Handling with a Robot Manipulator Using Learning Control

Daniele Ronzani1 ∗Shamil Mamedov1 ∗Jan Swevers ∗ ∗MECO Research Team, Dept. of Mechanical Engineering, KU Leuven, Belgium (e-mail: firstname.lastname@kuleuven.be) and DMMS lab, Flanders Make, Leuven, Belgium. arXiv:2211.11076v1 [cs.RO] 20 Nov 2022

## Abstract

Many industries extensively use flexible materials. Effective approaches for handling flexible objects with a robot manipulator must address residual vibrations. Existing solutions rely on complex models, use additional instrumentation for sensing the vibrations, or do not exploit the repetitive nature of most industrial tasks. This paper develops an iterative learning control approach that jointly learns model parameters and residual dynamics using only the interoceptive sensors of the robot. The learned model is subsequently utilized to design optimal point-to-point (PTP) trajectories that accounts for residual vibration, nonlinear kinematics of the manipulator and joint limits. We experimentally show that the proposed approach reduces the residual vibrations by an order of magnitude compared with optimal vibration suppression using the analytical model and threefold compared with the available state-of-the-art method. These results demonstrate that effective handling of a flexible object does not require neither complex models nor additional instrumentation.

Keywords: Iterative Learning Control, Vibration Suppression, Robotic Manipulation

## 1. INTRODUCTION

Innovative solutions in many industries require lighter, more durable, and often, consequently, flexible materials (Saadat and Nan, 2002). Applying standard solutions from rigid object manipulation to objects made from novel flexible materials lead to large vibrations. Existing feedback solutions require accurate sensing of the vibrations using an additional sensors and complex analytical or datadriven models. On the other hand, existing feedforward solutions increase the task execution time (Singer and Seering, 1990). Therefore, the industry can substantially benefit from new effective, yet simple solutions for flexible object handling.

In this paper we address the general problem of manipulating a flexible beam with a rigid robot arm (Kapsalas et al., 2018). We focus on solutions that do not use exteroceptive sensors for sensing vibrations of the beam – such as external force-torque sensors at the end-effector or position tracking system – only a joint torque estimator, available in the manipulator software, is used. Recently Mamedov et al. (2022) showed that using simple pendulum approximation of the beam and trajectory optimization, they can handle flexible objects better than existing methods. However, some residual vibration were still present.

Assuming that the beam handling is repetitive, this paper extends the work by Mamedov et al. (2022) and investigates whether vibrations can be further reduced by Iterative Learning Control (ILC). A typical ILC algorithm uses the output error of the current task execution to update the input of the next run (Bristow et al., 2006). Robotic manipulators have been a common application for such learning techniques since its first mention (Arimoto et al., 1984) to more recent advances (Ko ̧c et al., 2019). Generating a feasible input for robot manipulators with ILC requires the algorithm to cope with nonlinear dynamics and hard joint constraints. Wang et al. (2018) used a filterbased ILC with linearized model that demands a robust H∞design to account for such approximation. Steinhauser and Swevers (2017) obtained feasible trajectories with an optimization-based ILC formulation where the the nonlinear dynamics and joint constraints were directly accounted for. In this paper we adopt a similar optimization-based strategy. Specifically, the problem at hand requires designing a PTP trajectory for the manipulator which does not result in residual vibrations of the beam. Several ILC techniques for optimizing PTP trajectories are available, e.g. Freeman (2011), Son et al. (2013), however they do not consider residual vibrations after motion. In contrast, Van De Wijdeven and Bosgra (2008) proposed a vibration suppression ILC that is, however, based on a predefined trajectory. Nonetheless, their method accounts for residual vibrations by formulating the problem with a separate control and prediction horizon similar to the proposed ILC.

This paper proposes a vibration suppression ILC for flexible object handling with a robot manipulator. The approach exploits the generic formulation from Volckaert et al. (2013) of an explicit learning and control steps, shown to be equivalent to a norm-optimal ILC. The learning step consists of two estimation problems: the first, to learn a simple yet effective parametric model that approximates the flexible beam and considers the nonlinear kinematics of the robot manipulator; the second, to learn an equivalent output disturbance to account for the residual dynamics. Finally, in the control step, we formulate a vibration suppression Optimal Control Problem (OCP) for PTP motions that exploits the learned dynamics and accounts for input and joints limits. Namely, we make the following contributions:

• a measurement model for the external torque induced by a flexible object at the end-effector that accounts for the estimation error of the external torque provided by the manipulator software; • a generalization of OCP formulation from (Mamedov et al., 2022) that leverages the learned residual dynamics and exploit a time-optimal-like formulation to induce zero residual vibration; • experimental validation of the ILC scheme.

This paper is organized as follows: Section 2 addresses the modeling of the robot arm, beam and external torque sensing. Section 3 discusses the proposed ILC algorithm. Section 4 presents experimental results, followed by a discussion. Section 5 concludes the paper.

1 These authors contributed equally. ⋆This research was supported by the FWO-Vlaanderen through SBO project ELYSA for cobot applications (S001821N).

## 2. MODELING

The vibration suppression OCP PTP motion controller requires a system model. Flexible objects are infinite dimensional systems; they are accurately modeled by partial differential equations (PDE) that are computationally demanding to solve and are seldom used in control and trajectory optimization. In robotics, for computationally tractable modeling of flexible objects, researchers make simplifying assumptions to convert PDE to ordinary differential equations (Sakawa et al., 1985; Zhou et al., 2002). The model parameters in the above-mentioned methods are obtained from CAD models because otherwise, in practice, it is difficult to estimate them. Data-driven methods approach modeling beam dynamics differently; they infer the model structure from data (Kapsalas et al., 2018). For modeling the beam we adapt the simple lumped modeling approach from Mamedov et al. (2022) and briefly describe it in this section for completeness.

### 2.1 Manipulator dynamics

For a robot arm with ndof degrees of freedom (dof), let q ∈Rndof be the vector of joint positions and assume that: Assumption 1. The robot joint controller can accurately track the given joint reference trajectories.

Then, a double integrator model suffices to accurately describes the manipulators dynamics:

$$\ddot q=u.\tag{1}$$

### 2.2 Beam dynamics on the end-effector

For modeling the beam dynamics manipulated by a robot arm, we make another critical and simplifying assumption: Assumption 2. The beam can be approximated by a simple pendulum of mass m and lenght l connected to the end-effector of a robot arm through passive revolute joint with stiffness k and damping c, as shown in Fig. 1.

Fig. 1. Approximation of a beam attached to the end-effector of a robot arm with a simple pendulum of length l and a lumped mass m connected to the end-effector through a passive revolute joint with stiffness k and damping c.

By making such assumption, we consider only the first natural frequency of a beam and only the lateral vibrations.

To derive the pendulum dynamics using the Lagrange formulation (Sciavicco and Siciliano, 2001, Ch. 7), let p0 m ∈R3 denote the position of the pendulum mass m in the robot’s base frame

$$p_m^0(q,\theta)=p_b^0(q)+lR_b^0(q)R_z(\theta)i.\tag{2}$$

where [p0 b R0 b] = fk(q) are the position and the orientation of the origin of frame {b}, connected to the end-effector, in base frame {0}, respectively and are obtained from the forward kinematics of the manipulator, Rz(θ) ∈SO(3) is a rotation matrix around Zb axis, θ is the angular position of the pendulum and i = [1 0 0]⊤is a unit vector. From now on, we drop superscript (0) and explicit dependence of variables on joint positions q and velocities ̇q for convenience. Using (2) and its time derivative, it is possible to formulate the Lagrangian. Finally, applying the Lagrange equations leads the final expression for the pendulum dynamics ̈

$$\begin{aligned}
\ddot\theta &= f_p(q,\dot q,\theta,\dot\theta)\\
&=-\frac{c\dot\theta+k\theta}{ml^2}+\frac1l i^\top\left(\frac{dR_z(\theta)}{d\theta}\right)^\top R_b^\top(g-\ddot p_b)\\
&\quad-i^\top\left(\frac{dR_z(\theta)}{d\theta}\right)^\top R_b^\top S(\dot\omega_b)R_bR_z(\theta)i\\
&\quad+i^\top\left(\frac{dR_z(\theta)}{d\theta}\right)^\top R_b^\top S(\omega_b)^\top S(\omega_b)R_bR_z(\theta)i .
\end{aligned}\tag{3}$$

where ωb ∈R3 and ̇ωb ∈R3 are the angular velocity and acceleration of frame {b} with respect to {0} expressed in {0} respectively, S( ̇ωb) := ̇RbR⊤ b ∈R3×3 is a skewsymmetric matrix and g = [0 0 −9.81]⊤m/s2 is the gravity acceleration vector.

### 2.3 External torque sensing

Any control strategy that attempts to improve the manipulation of the flexible beam requires measurements or estimates of the beam motion in response to the control actions. Hence, in this subsection we develop an output model which complements the setup dynamics model from Mamedov et al. (2022).

In absence of exteroceptive sensors, the beam dynamics can be inferred from the torque that its motion generates at frame {b} along the Zb axis (see Fig. 1). Following the pendulum approximation of the beam (3), this reaction torque in frame {b} along the Zb axis is written as:

$$\tau:=\tau_{b,z}^{b}=-c\dot\theta-k\theta.\tag{4}$$

The software available in the robot manipulator drive system provides a filtered version of the external joint torque estimates τext (Mamedov and Mikhel, 2020; Petrea et al., 2021) that is based on the dynamic model of the robot and torque measurement either at the joint or motor side. Therefore, a filtered version ˆτb,z in (4) is retrieved by using ˆτext and the robots kinematics to compute the external wrench ˆFb at the {b}:

$$J_b^b(q)^\top\hat\tau_{\mathrm{ext}}=\hat F_b^b=[\hat F_{b,x}^b\ \hat F_{b,y}^b\ \hat F_{b,z}^b\ \hat\tau_{b,x}^b\ \hat\tau_{b,y}^b\ \hat\tau_{b,z}^b]^\top .\tag{5}$$

where Jb b is the manipulator Jacobian in the {b} frame. As our variable of interest τ (4) can only be retrieved from its filtered version ˆτ := ˆτ b b,z, we make the following output modeling assumption: Assumption 3. The available output measurement is the external torque estimate in the frame {b} along the Zb axis, filtered with a first-order low-pass filter:

$$\begin{aligned}\dot{\hat\tau}&=f_\tau(\hat\tau,\tau,\tau_e)=-a\hat\tau+a(\tau+\tau_e),\\y&=\hat\tau .\end{aligned}\tag{6}$$

where a is the inverse of the time constant of the filter and τe is a torque error given by assuming the following: Assumption 4. The external torque estimator might not be correctly initialized but it converges exponentially. where τe,0 is the unknown initial estimator error.

$$\dot\tau_e=-b\tau_e,\qquad\tau_e(0)=\tau_{e,0}.\tag{7}$$

### 2.4 Setup dynamics

The setup model describes the dynamics later used by the learning algorithm to accomplish the task at hand. For this purpose the model is enhanced with a disturbance d that affect the reaction torque (4) as in order to capture the residual dynamics. Also, the dependency of the dynamics on a parameter p is made explicit, resulting in a model of the form ̇x = f(x, u, p, d) and output map y = h(x, u, p, d). The setup model combines the manipulator dynamics (1), the beam dynamics (3), the reaction torque filtering dynamics (6)-(8).

$$\tau:=-c\dot\theta-k\theta+d.\tag{8}$$

$$\dot x=[\dot q^\top\ \dot\theta\ u^\top\ f_p(\cdot)\ f_\tau(\cdot)\ {-b\tau_e}]^\top.\tag{9a}$$

$$y=\hat\tau.\tag{9b}$$

where x =  qT θ ̇qT ̇θ ˆτ τe T ∈Rnx is the state of the system with dimension nx = 2 (ndof + 1) + 2, p = [k c m l a b τe,0]⊤is the vector of the parameters of the system and u is the control input as shown in (1). In the rest of this paper, we use discretized the setup dynamics xk+1 = F (xk, uk, p, d) – obtained from (9a) using a 4th-order Runge-Kutta integrator – and the output map yk = H(xk, uk, p, d) := h(·) obtained from (9b) .

## 3. ITERATIVE LEARNING CONTROL

This section introduces the overall structure of the proposed ILC algorithm for vibration free handling of a flexible object and subsequently details the two separate steps of the approach. We use the following notation: (·)i denotes a particular iteration i ∈Z+ of the ILC; (·)k denotes a particular time sample k ∈Z and ̄(·) indicates that the variable is pre-computed and/or given.

### 3.1 Algorithm/outline of the approach

Algorithm 1. Vibration free flexible object handling ILC.

1. Require prior parameters and disturbance p⁰, d⁰.
2. Compute u¹ = ocp(p⁰, d⁰).
3. Set i = 1. While i ≤ i_max, perform the following steps.
4. Measure the system response ỹⁱ = system_response_measurement(uⁱ).
5. Estimate pⁱ = parameter_estimation(ỹⁱ, uⁱ, pⁱ⁻¹).
6. Estimate dⁱ = disturbance_estimation(ỹⁱ, uⁱ, pⁱ, dⁱ⁻¹).
7. Compute uⁱ⁺¹ = ocp(pⁱ, dⁱ, uⁱ).
8. Increment i by 1.

Algorithm 1 shows the general outline of proposed ILC. It start with generating the first control input u1 is based on the given priors p0 and d0. Next, the algorithm proceeds by iterating between: collecting the system response measurements ̃yi,ui, learning the parametric and residual dynamics pi, di and computing the next control action ui+1 for vibration free handling.

### 3.2 Learning step

Traditionally, ILC learns from the tracking error to update the next input. In the proposed approach, the learning is performed by explicitly correcting the model and learning the residual dynamics given the current experiment data ui, ̃yi.

In the first learning step, the model parameters pi are obtained by solving the following nonlinear least-square estimation problem:

$$\begin{aligned}
\min_{x,\theta_0,p}\quad &\sum_{k=0}^{N-1}\left[\|\tilde y_k^i-y_k^i\|_2^2+\underbrace{\|p\|_{V_1}^2}_{r_{p,1}}+\underbrace{\|p-p^{i-1}\|_{V_2}^2}_{r_{p,2}}\right] && (10a)\\
\text{约束}\quad &x_{k+1}=F(x_k,u_k^i,p),\quad k=0,\ldots,N-1 && (10b)\\
&y_k=H(x_k,u_k^i,p),\quad k=0,\ldots,N-1 && (10c)\\
&f_{p,\mathrm{eq}}(\bar q_0,\theta_0,p)=0 && (10d)\\
&x_0=[\bar q_0^\top\ \theta_0\ 0^\top\ \hat\tau_0\ \tau_{e,0}]^\top && (10e)\\
&p\in\mathcal P. && (10f)
\end{aligned}$$

where P is a feasible sets for the parameters, fp,eq(q, θ, p) := fp(q, 0, θ, 0, p) and θ0 is the equilibrium position of the pendulum. The main objective is to minimize the prediction error of the parametric model, i.e. (10b) and (10c) refer to the setup model (9) where the disturbance d is ignored. In the objective (10a) two regularization terms are added: rp,1, known as Tikhonov or Ridge regression (Boyd and Vandenberghe, 2004, Chp. 6.3.2), improves the conditioning of the problem but introduces a bias; rp,2 regularizes the change in iteration domain to decrease the learning rate and hence to improve robustness against nonrepetitive components, such as noise.

The second step in the learning procedure consists of capturing – as an equivalent disturbance di – the residual dynamics that cannot be described by the parametric model. This is achieved by the following estimation problem where the model parameters are now set to the estimate pi from the previous step:

$$\begin{aligned}
\min_{x,d}\quad &\sum_{k=0}^{N-1}\biggl[\|\tilde y_k^i-y_k^i\|_2^2+\underbrace{\|d_k\|_{w_1}^2}_{r_{d,1}}+ && (11a)\\
&\qquad\underbrace{\|d_k-d_k^{i-1}\|_{w_2}^2}_{r_{d,2}}\biggr]+\sum_{k=0}^{N-2}\underbrace{\|d_{k+1}-d_k\|_{w_3}^2}_{r_{d,3}} && (11b)\\
\text{约束}\quad &x_{k+1}=F(x_k,u_k^i,p^i,d_k),\quad k=0,\ldots,N-1 && (11c)\\
&y_k=H(x_k,u_k^i,p^i,d_k),\quad k=0,\ldots,N-1 && (11d)\\
&x_0=[\bar q_0^\top\ \theta_0^i\ 0^\top\ \hat\tau_0^i\ \tau_{e,0}^i]^\top . && (11e)
\end{aligned}$$

Similar to (10), regularization terms are added to the main objective that minimizes the prediction error. rd,1 penalizes the magnitude of the disturbance i.e. prevents dk from becoming too large. rd,2 increases robustness and regulates the learning rate. An additional regularization term rd,3 is added in(11b) to penalize the rate of change in time domain of the disturbance. This term imitates a low-pass filtering effect on the disturbance estimate and increases robustness w.r.t. measurements and process noise (Boyd and Vandenberghe, 2004, Ch. 6.3.2).

### 3.3 Control step

The vibration free flexible object handling task consists of a PTP motion between two resting pose of the flexible beam connected to the end-effector. Such task is defined by the initial rest pose of the setup, determined by ̄q0 and ̄θ0; and final rest pose ̄pb,f, ̄Rb,f, determined by ̄qf, with the corresponding equilibrium of the pendulum ̄θf. We compute the feedforward joint acceleration ui+1 by solving the OCP that follows while using the current learned model information

$$\begin{aligned}
\min_{x,u}\quad&\phi_c(x,u,u^i)+\phi_p(\theta,\dot\theta,\tau) && (12a)\\
\text{约束}\quad&x_{k+1}=F(x_k,u_k^i,p^i,d_k^i),\quad k=0,\ldots,N_p-1 && (12b)\\
&\tau_k=-k\theta_k-c\dot\theta_k+d_k^i && (12c)\\
&x_0=[\bar q_0^\top\ \bar\theta_0\ 0^\top]^\top,\quad u_0=0 && (12d)\\
&p_b(q_{N_c})=\bar p_{b,f},\quad\dot q_{N_c}=0 && (12e)\\
&u_k=0,\quad k=N_c-1,\ldots,N_p-1 && (12f)\\
&e_O(R_b(q_{N_c}),\bar R_{b,f})=0_{3\times1} && (12g)\\
&x\in\mathcal X,\quad u\in\mathcal U,\quad\dot u\in\mathcal J . && (12h)
\end{aligned}$$

where τk = τb,z,k + dk is the prediction of the pendulum reaction torque with the equivalent disturbance dk of the residual dynamics; eO(·) ∈R3 is a function for computing the orientation error between two frames (Sciavicco and Siciliano, 2001, Ch.3); X, U, and J are feasible sets for states, controls, and rate of change of controls. In the problem formulation (12), we consider a control horizon of N samples in which the motion is executed and for which a control horizon cost term in (12a) is designed to enforce a desirable motion of the robot manipulator:

$$\begin{aligned}
\phi_c(\cdot)={}&\sum_{k=0}^{N_c}\|x_k-x_0\|_Q^2+\sum_{k=0}^{N_c-1}\|u_k\|_{R_1}^2\\
&+\sum_{k=0}^{N_c-2}\|u_{k+1}-u_k\|_{R_2}^2 .
\end{aligned}\tag{13}$$

where Q ∈Rnx×nx, R1 ∈Rndof×ndof, R2 ∈Rndof×ndof are the weights for penalizing deviation of states from the initial state (to avoid excessive movements of the robot), inputs, prior input and jerks, respectively. Additionally, we consider an extended prediction horizon from Nc to Np, in which the controls are set to zero (12f), that is used to penalize the residual vibration occurring after the motion by means of the prediction horizon cost in (12a):

$$\begin{aligned}
\phi_p(\cdot)=\sum_{k=N_c}^{N_p-1}\gamma^k\Big[
&\underbrace{\rho_1\|\theta_k-\bar\theta_f\|_1}_{o_1}+
\underbrace{\rho_2\|\dot\theta_k\|_1}_{o_2}\\
&+\underbrace{\rho_3\|\tau_k-\bar\tau_f\|_1}_{o_3}\Big].
\end{aligned}\tag{14}$$

The residual vibration are observed through θk, ̇θk and τk and hence all three are considered in (14), each with their own weight ρ1, ρ2 and ρ3 respectively. The objective terms o1 and o2 penalize the prediction of the residual vibration by the parametric model. The aim is to keep θk close to the equilibrium position ̄θf and ̇θk equal to zero during the time horizon following the robot motion. Additionally, the term o1 penalizes the residual vibration as predicted by the torque τk (12c) which includes the residual dynamics given by di k. To achieve vibration suppression τk should be equal to the equilibrium reaction torque given by ̄τf = −k θf + 1 Np−N PNp−1 k=N dk. Finally, note that all the terms in (14) employ the sparsity promoting l1-norm and are weighted by an exponentially increasing weight γ > 1. This is done with the purpose of promoting zero residual vibration as early as possible after finishing the robot motion, that is as close as possible after reaching time instance Nc. A similar strategy is adopted in (Verschueren et al., 2018) for a time-optimal model predictive control formulation.

### 3.4 Numerical implementation

In this work, we use CasADi (Andersson et al., 2019) to formulate the optimization problems (10), (11) and (12) as nonlinear programs (NLP) following the multipleshooting method. The NLPs are solved using the nonlinear optimization solver IPOPT (W ̈achter and Biegler, 2006) which implements an interior-point method. Moreover, we retrieve the computations of velocities and accelerations of the end-effector – i.e, first- and second-order kinematics required in (10), (11) and (12)– from the forward pass of the recursive Newton-Euler algorithm, which exploits the sparsity of the kinematic model unlike algorithmic differentiation. Such efficient functions for kinematics (and their derivatives) are generated by using Pinocchio (Carpentier et al., 2019). The code used in this work is publicly available on a GitHub repository 2 . 2 https://github.com/danieleR3/beam_handling_ilc

## 4. EXPERIMENTS

In this section, we describe the experimental setup, the task and the ILC settings. Then, we present the experimental validation of the proposed approach and compare it with an existent solution.

### 4.1 Setup description

The setup used to validate our approach consists of a 7-dof Franka Emika Panda manipulator and a flexible beam with dimensions 60 × 6 × 0.1 cm rigidly attached to the arm’s end-effector. The beam is made of stainless steel 316L with ρ = 6.3 g/cm3, EI = 1.267 N · m2. The actual inputs to the setup are reference joint velocities ̇qr(t) retrieved by integrating the joint accelerations ui. The given outputs from the setup are joint positions q(t), velocities ̇q(t) and estimated filtered external torques ˆτext(t) at 1kHz as detailed in section 2.3.

### 4.2 Task definitions and ILC settings

To demonstrate the functioning and the effectiveness of the proposed ILC we consider the following beam handling task: starting from q0 = [−π 2 , −π 6 , 0, −2π 3 , 0, π 2 , π 4 ]⊤move the end-effector by [0.20 0 −0.20]⊤m relative to {0} within 0.48 s. The ILC algorithm is initialized with p0 obtained analytically from the beam material properties, as detailed in (Sakawa et al., 1985), and d0 = 0. The estimation problems (10) and (11) consider a horizon of N = 240 samples with integration interval of 6·10−3 s. Likewise, the control and prediction horizons in (12) consist respectively of Nc = 48, Np = 144 samples with integration interval of 10−2 s.

The proposed ILC approach is compared with the baseline approach, described in (Mamedov et al., 2022), that represent a special case of the OCP (12) where only the parametric model is considered. The model parameters used in baseline were determined by means of a datadriven method that rely on several ad hoc experiments.

To quantify the performance of the experiments we define as metric the normalized integral of the absolute value of the zero mean residual vibrations (vibrations that persist after the end of the motion)

$$V=\frac{1}{N_r}\sum_{k=N}^{N+N_r}\left|\hat\tau-\bar{\hat\tau}\right|.\tag{15}$$

where ̄ˆτ is the average value of ˆτ and Nr are samples of a sufficiently long time horizon such that it contains several of its periods in case of significant vibrations. In this paper, we consider a time window of 5 s in addition to the task motion time.

### 4.3 Validation

Fig. 2. Top: error norm along the ILC iterations between the predicted, from (12), and the measured output. Bottom: comparison of the measured and prediction output for ilc and ilc-p at the 10-th iteration.

Fig. 3. Top: comparison of the vibration performance metric along the ILC iteration. Bottom: comparison of the residual vibrations induced in the measurements ˆτ for the first and last iteration of ilc and ilc-p and for the baseline.

The proposed ILC algorithm combines a parametric model and a disturbance that represents the residual dynamics. To understand its functioning, we perform Algorithm 1 (ilc) and compare it to the case where the parameter estimation does not include the residual dynamics (ilcp), i.e., di = 0. Figure 2 shows that by combining the parametric and the disturbance models, the ilc more accurately predicts the output with respect to ilc-p, especially the residual vibrations. This result motivates the need to learn the residual dynamics and leverage it via the extended prediction horizon cost (14). Figure 3 compares the performance of both ilc, ilc-p and the baseline. The top figures shows the evolution of the residual vibrations as a function of the ILC iterations. ilc achieves nearly zero residual after a short time interval, especially compared to the first experiment that exploits the analytical model. Despite of that, ilc-p still achieve a considerable reduction of the vibration w.r.t the initial experiment and obtains a comparable vibration suppression to baseline. Note that ilc and ilc-p learn the model parameter by exploiting the execution of the task, while baseline requires adhoc experiments prior to the task. A visual demonstration of the experiments can be found at https://youtu.be/ c8vi91NDlkg.

## 5. CONCLUSION

This paper proposes an ILC algorithm for vibration free flexible object handling with a robot manipulator. Assuming that the beam handling is repetitive, this paper extends the work by Mamedov et al. (2022). We present a measurement model for the external torque induced by the flexible object that accounts for the estimation error introduced by the manipulator software. The model enables learning of a parametric model and residual dynamics without relying on any exteroceptive sensors. Unlike other ILC approaches, the proposed algorithm introduces a PTP optimal control strategy that accounts for residual vibration, nonlinear kinematics and physical limits of the manipulator. The approach is experimentally validated and shows a threefold improvement compared with the available state-of-the-art method. This result is mainly due to estimating and exploiting the residual dynamics. This work can provide a solution for learning PTP motion primitives useful for executing more challenging and industrially relevant handling tasks.

## References

Andersson, J.A.E., Gillis, J., Horn, G., Rawlings, J.B., and Diehl, M. (2019). CasADi – A software framework for nonlinear optimization and optimal control. Mathematical Programming Computation, 11(1), 1–36. doi: 10.1007/s12532-018-0139-4.

Arimoto, S., Kawamura, S., and Miyazaki, F. (1984). Bettering operation of Robots by learning. of Robotic Systems, 1(2), 123–140. 4620010203.

Boyd, S. and Vandenberghe, L. (2004). Convex Optimization. Cambridge University Press.

Bristow, D.A., Tharayil, M., and Alleyne, A.G. (2006). Survey Of Iterative Learning Control: A Learning-Based Method for High-Performance Tracking Control. IEEE Control Systems, 26(3), 96–114. doi:10.1109/MCS.2006. 1636313.

Carpentier, J., Saurel, G., Buondonno, G., Mirabel, J., Lamiraux, F., Stasse, O., and Mansard, N. (2019). The pinocchio c++ library – a fast and flexible implementation of rigid body dynamics algorithms and their analytical derivatives. In IEEE International Symposium on System Integrations (SII).

Freeman, C.T. (2011). Constrained Point-to-Point Iterative Learning Control. IFAC Proceedings Volumes, 44(1), 3611–3616. doi:10.3182/20110828-6-IT-1002.00231.

Kapsalas, C.N., Sakellariou, J.S., Koustoumpardis, P.N., and Aspragathos, N.A. (2018). An ARX-based method for the vibration control of flexible beams manipulated by industrial robots. Robotics and Computer-Integrated Manufacturing, 52, 76–91. doi:10.1016/j.rcim.2017.11. 001.

Ko ̧c, O., Maeda, G., and Peters, J. (2019). Optimizing the Execution of Dynamic Robot Movements with Learning Control. IEEE Transactions on Robotics, 35(4), 909– 924. doi:10.1109/TRO.2019.2906558.

Mamedov, S., Astudillo, A., Ronzani, D., Decr ́e, W., No ̈el, J.P., and Swevers, J. (2022). strategy for handling a flexible beam with a robot manipulator. arXiv preprint arXiv:2210.00578.

Mamedov, S. and Mikhel, S. (2020). Practical aspects of model-based collision detection. Frontiers in Robotics and AI, 7, 571574.

Petrea, R.A.B., Bertoni, M., and Oboe, R. (2021). On the interaction force sensing accuracy of franka emika panda robot. In IECON 2021–47th Annual Conference of the IEEE Industrial Electronics Society, 1–6. IEEE.

Saadat, M. and Nan, P. (2002). Industrial applications of automatic manipulation of flexible materials. Industrial Robot, 29(5), 434–442. doi:10.1108/01439910210440255.

Sakawa, Y., Matsuno, F., and Fukushima, S. (1985). Modeling and feedback control of a flexible arm. Journal of Robotic Systems, 2(4), 453–472. doi:10.1002/rob. 4620020409.

Sciavicco, L. and Siciliano, B. (2001). Modelling and control of robot manipulators. Springer Science & Business Media.

Singer, N.C. and Seering, W.P. (1990). Preshaping Command Inputs to Reduce System Vibration. Journal of Dynamic Systems, Measurement, and Control, 112(1), 76–82. doi:10.1115/1.2894142.

Son, T.D., Ahn, H.S., and Moore, K.L. (2013). Iterative learning control in optimal tracking problems with specified data points. Automatica, 49(5), 1465–1472. doi: 10.1016/J.AUTOMATICA.2013.02.008.

Steinhauser, A. and Swevers, J. (2017). Iterative Learning of Feasible Time-optimal Trajectories for Robot Manipulators. IFAC-PapersOnLine, 50(1), 12095–12100. doi: 10.1016/j.ifacol.2017.08.2123.

Van De Wijdeven, J. and Bosgra, O. (2008). Residual vibration suppression using Hankel iterative learning control. International Journal of Robust and Nonlinear Control, 18(10), 1034–1051. doi:10.1002/rnc.1228.

Verschueren, R., Ferreau, H.J., Zanarini, A., Mercangoz, M., and Diehl, M. (2018). A stabilizing nonlinear model predictive control scheme for time-optimal point-topoint motions. 2017 IEEE 56th Annual Conference on Decision and Control, CDC 2017, 2018-January, 2525– 2530. doi:10.1109/CDC.2017.8264024.

Volckaert, M., Diehl, M., and Swevers, J. (2013). Generalization of norm optimal ILC for nonlinear systems with constraints. Mechanical Systems and Signal Processing, 39(1-2), 280–296. doi:10.1016/j.ymssp.2013.03.009.

W ̈achter, A. and Biegler, L.T. (2006). On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming. Mathematical programming, 106(1), 25–57.

Wang, C., Zheng, M., Wang, Z., Peng, C., and Tomizuka, M. (2018). Robust iterative learning control for vibration suppression of industrial robot manipulators. Journal of Dynamic Systems, Measurement and Control, Transactions of the ASME, 140(1). doi:10.1115/1. 4037265.

Zhou, T., Goldenberg, A.A., and Zu, J.W. (2002). Modal force based input shaper for vibration suppression of flexible payloads. Proceedings - IEEE International Conference on Robotics and Automation, 3(May), 2430– 2435. doi:10.1109/robot.2002.1013596.
