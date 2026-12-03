# 使用学习控制实现机械臂无振动搬运柔性物体

Daniele Ronzani、Shamil Mamedov、Jan Swevers

比利时鲁汶大学机械工程系 MECO 研究团队及 Flanders Make 鲁汶 DMMS 实验室。

arXiv:2211.11076v1，2022 年 11 月 20 日。

## 摘要

许多行业大量使用柔性材料。机械臂要有效搬运柔性物体，必须处理残余振动。现有方案往往依赖复杂模型、使用额外仪器测量振动，或未利用大多数工业任务的重复性。本文提出一种迭代学习控制（Iterative Learning Control, ILC）方法，仅使用机器人的内部传感信息，同时学习模型参数和残余动力学。随后利用学习所得的模型设计最优点到点（Point-to-Point, PTP）轨迹，将残余振动、机械臂的非线性运动学及关节限制纳入设计。实验表明，与采用解析模型的最优抑振相比，本方法将残余振动降低约一个数量级；与已有先进方法相比，降至约三分之一。这些结果表明，可以在无需复杂模型和附加仪器的情况下有效搬运柔性物体。

**关键词：** 迭代学习控制、振动抑制、机器人操作。

## 1. 引言

许多行业的创新方案要求材料更轻、更耐用，因此往往也更柔软（Saadat 和 Nan，2002）。如果直接把刚性物体的标准操作方法用于由新型柔性材料制成的物体，就会产生较大的振动。现有反馈方案需要通过额外传感器精确测量振动，并采用复杂的解析模型或数据驱动模型。现有前馈方案则会延长任务执行时间（Singer 和 Seering，1990）。因此，工业应用可以从新的、简洁有效的柔性物体搬运方案中受益。

本文研究刚性机械臂操作柔性梁这一一般性问题（Kapsalas 等，2018）。我们关注无需外部感知传感器测量梁振动的方案，例如无需末端外置力与力矩传感器或位置跟踪系统，只使用机械臂软件自带的关节力矩估计器。Mamedov 等（2022）表明，将梁近似为简单摆并优化轨迹，可以取得优于已有方法的搬运效果，但仍会留下部分残余振动。

在梁的搬运任务具有重复性的假设下，本文延续 Mamedov 等（2022）的工作，研究能否通过 ILC 进一步减小振动。典型的 ILC 算法用当前任务执行时的输出误差更新下一次运行的输入（Bristow 等，2006）。机械臂是这类学习技术的常见应用，从早期的 Arimoto 等（1984）到较新的 Koç 等（2019）均有研究。要用 ILC 为机械臂生成可行输入，算法必须处理非线性动力学和关节硬约束。Wang 等（2018）使用基于滤波器的 ILC 和线性化模型，需要用鲁棒 $H_\infty$ 设计弥补近似误差。Steinhauser 和 Swevers（2017）使用基于优化的 ILC，在问题中直接考虑非线性动力学及关节约束，从而得到可行轨迹。本文采用类似的优化思路，具体目标是设计使柔性梁不产生残余振动的机械臂 PTP 轨迹。已有若干面向 PTP 轨迹优化的 ILC 方法（Freeman，2011；Son 等，2013），但它们没有考虑运动结束后的残余振动。Van De Wijdeven 和 Bosgra（2008）提出的抑振 ILC 能处理残余振动，但需要预定义轨迹。该工作通过区分控制时域与预测时域纳入残余振动，这与本文的方法类似。

本文提出一种用于机械臂搬运柔性物体的抑振 ILC。我们采用 Volckaert 等（2013）的通用表述，将学习与控制作为显式的两个步骤。已有研究表明，该表述与范数最优 ILC 等价。学习步骤包含两个估计问题：首先学习一个简单而有效的参数模型，在近似柔性梁的同时考虑机械臂的非线性运动学；其次学习一个等效输出扰动，用来描述残余动力学。在控制步骤中，我们利用学习所得的动力学，针对 PTP 运动建立一个抑振最优控制问题（Optimal Control Problem, OCP），并纳入输入与关节限制。具体贡献如下。

- 建立柔性物体在末端执行器处诱发外部力矩的测量模型，并纳入机械臂软件给出的外部力矩估计误差。
- 推广 Mamedov 等（2022）的 OCP，利用学到的残余动力学和类似时间最优的表述，使运动结束后尽快达到零残余振动。
- 通过实验验证 ILC 方案。

第 2 节建立机械臂、柔性梁和外部力矩感知的模型。第 3 节介绍 ILC 算法。第 4 节给出实验结果与讨论，第 5 节总结全文。

Daniele Ronzani 与 Shamil Mamedov 贡献相同。本研究由 FWO-Vlaanderen 通过协作机器人应用相关的 SBO 项目 ELYSA（S001821N）资助。

## 2. 建模

使用 OCP 实现 PTP 运动抑振需要系统模型。柔性物体是无限维系统，偏微分方程（PDE）能够准确描述其行为，但求解成本较高，因此在控制和轨迹优化中较少使用。为了让机器人中的柔性物体模型便于计算，研究者采用简化假设，将 PDE 转化为常微分方程（Sakawa 等，1985；Zhou 等，2002）。这些方法从 CAD 模型获得参数，因为实践中很难用其他方式估计。数据驱动方法则通过数据推断梁的模型结构（Kapsalas 等，2018）。本文沿用 Mamedov 等（2022）的简单集中参数模型，下文简述该模型。

### 2.1 机械臂动力学

对于具有 $n_{\mathrm{dof}}$ 个自由度的机械臂，令 $q\in\mathbb R^{n_{\mathrm{dof}}}$ 表示关节位置向量。**假设 1：** 机器人的关节控制器能够准确跟踪给定的关节参考轨迹。

于是，可用双积分器描述机械臂动力学，其中 $\ddot q$ 为关节加速度向量，$u$ 为输入，即参考关节加速度。两者均属于 $\mathbb R^{n_{\mathrm{dof}}}$。

$$\ddot q=u.\tag{1}$$

### 2.2 末端执行器上的柔性梁动力学

对机械臂操作的柔性梁建模时，引入以下关键的简化假设。**假设 2：** 将梁近似为质量 $m$、长度 $l$ 的简单摆，经由刚度为 $k$、阻尼为 $c$ 的被动转动关节连接到机械臂末端，如图 1 所示。

![图 1：柔性梁的等效摆模型](assets/figures/fig-01.png)

**图 1.** 用长度为 $l$、集中质量为 $m$ 的简单摆近似安装在机械臂末端的梁。摆通过刚度为 $k$、阻尼为 $c$ 的被动转动关节连接到末端。

该假设仅考虑梁的一阶固有频率和横向振动。

为了用拉格朗日方法推导摆动力学（Sciavicco 和 Siciliano，2001，第 7 章），令 $p_m^0\in\mathbb R^3$ 表示质量 $m$ 在机器人基坐标系中的位置。

$$p_m^0(q,\theta)=p_b^0(q)+lR_b^0(q)R_z(\theta)i.\tag{2}$$

机械臂正运动学 $[p_b^0\ R_b^0]=f_k(q)$ 给出与末端执行器相连的坐标系 $\{b\}$ 相对于基坐标系 $\{0\}$ 的原点位置及姿态。$R_z(\theta)\in SO(3)$ 为绕 $Z_b$ 轴的旋转矩阵，$\theta$ 为摆角，$i=[1\ 0\ 0]^\top$ 为单位向量。为简洁起见，下文省略上标 0 以及变量对 $q$ 和 $\dot q$ 的显式依赖。用式（2）及其时间导数构造拉格朗日量，再应用拉格朗日方程，可得到摆动力学：

$$\begin{aligned}
\ddot\theta &= f_p(q,\dot q,\theta,\dot\theta)\\
&=-\frac{c\dot\theta+k\theta}{ml^2}+\frac1l i^\top\left(\frac{dR_z(\theta)}{d\theta}\right)^\top R_b^\top(g-\ddot p_b)\\
&\quad-i^\top\left(\frac{dR_z(\theta)}{d\theta}\right)^\top R_b^\top S(\dot\omega_b)R_bR_z(\theta)i\\
&\quad+i^\top\left(\frac{dR_z(\theta)}{d\theta}\right)^\top R_b^\top S(\omega_b)^\top S(\omega_b)R_bR_z(\theta)i .
\end{aligned}\tag{3}$$

其中 $\omega_b,\dot\omega_b\in\mathbb R^3$ 分别表示坐标系 $\{b\}$ 相对于 $\{0\}$ 的角速度和角加速度，均用 $\{0\}$ 表示。$S(\dot\omega_b):=\dot R_bR_b^\top\in\mathbb R^{3\times3}$ 是反对称矩阵（这里沿用原文记号），$g=[0\ 0\ {-9.81}]^\top\,\mathrm{m/s^2}$ 是重力加速度向量。

### 2.3 外部力矩感知

为改进柔性梁的操作，需要测量或估计梁对控制输入的运动响应。因此，本节建立一个输出模型，补充 Mamedov 等（2022）的装置动力学模型。

没有外部感知传感器时，可以通过梁的运动在坐标系 $\{b\}$ 中沿 $Z_b$ 轴产生的力矩推断梁的动力学（见图 1）。根据式（3）的摆近似，这个反作用力矩为

$$\tau:=\tau_{b,z}^{b}=-c\dot\theta-k\theta.\tag{4}$$

机械臂驱动系统的软件提供经滤波的外部关节力矩估计 $\hat\tau_{\mathrm{ext}}$。该估计基于机器人的动力学模型和关节侧或电机侧的力矩测量（Mamedov 和 Mikhel，2020；Petrea 等，2021）。因此，将该估计与机器人运动学结合，用于计算坐标系 $\{b\}$ 中的外部力与力矩向量，即可从其中取出式（4）所需的滤波量 $\hat\tau_{b,z}$。

$$J_b^b(q)^\top\hat\tau_{\mathrm{ext}}=\hat F_b^b=[\hat F_{b,x}^b\ \hat F_{b,y}^b\ \hat F_{b,z}^b\ \hat\tau_{b,x}^b\ \hat\tau_{b,y}^b\ \hat\tau_{b,z}^b]^\top .\tag{5}$$

$J_b^b$ 为坐标系 $\{b\}$ 中的机械臂雅可比矩阵。目标量 $\tau$ 只能通过滤波后的 $\hat\tau:=\hat\tau^b_{b,z}$ 获得，因此引入输出建模假设。**假设 3：** 可用的输出测量是坐标系 $\{b\}$ 中沿 $Z_b$ 轴的外部力矩估计，经过一阶低通滤波。式（5）的矩阵乘法按原文保留。

$$\begin{aligned}\dot{\hat\tau}&=f_\tau(\hat\tau,\tau,\tau_e)=-a\hat\tau+a(\tau+\tau_e),\\y&=\hat\tau .\end{aligned}\tag{6}$$

其中 $a$ 是滤波器时间常数的倒数，$\tau_e$ 是力矩估计误差。**假设 4：** 外部力矩估计器的初始值可能不准确，但误差按指数衰减。$\tau_{e,0}$ 表示未知的初始估计误差。

$$\dot\tau_e=-b\tau_e,\qquad\tau_e(0)=\tau_{e,0}.\tag{7}$$

### 2.4 装置动力学

装置模型描述学习算法用于完成搬运任务的动力学。为描述残余动力学，在式（4）的反作用力矩中引入扰动 $d$，并显式写出对参数 $p$ 的依赖，得到状态方程 $\dot x=f(x,u,p,d)$ 和输出映射 $y=h(x,u,p,d)$。装置模型由式（1）的机械臂动力学、式（3）的柔性梁动力学以及式（6）至（8）的反作用力矩滤波动力学组成。

$$\tau:=-c\dot\theta-k\theta+d.\tag{8}$$

$$\dot x=[\dot q^\top\ \dot\theta\ u^\top\ f_p(\cdot)\ f_\tau(\cdot)\ {-b\tau_e}]^\top.\tag{9a}$$

$$y=\hat\tau.\tag{9b}$$

系统状态为 $x=[q^\top\ \theta\ \dot q^\top\ \dot\theta\ \hat\tau\ \tau_e]^\top\in\mathbb R^{n_x}$，其中 $n_x=2(n_{\mathrm{dof}}+1)+2$。参数向量为 $p=[k\ c\ m\ l\ a\ b\ \tau_{e,0}]^\top$，$u$ 为式（1）的控制输入。下文采用四阶 Runge–Kutta 积分器将式（9a）离散为 $x_{k+1}=F(x_k,u_k,p,d)$，并用式（9b）得到 $y_k=H(x_k,u_k,p,d):=h(\cdot)$。

## 3. 迭代学习控制

本节先介绍无振动搬运的 ILC 框架，再详述学习与控制两个步骤。上标 $i\in\mathbb Z_+$ 表示 ILC 的第 $i$ 次迭代，下标 $k\in\mathbb Z$ 表示时间采样点，上横线表示预先计算或给定的量。

### 3.1 算法流程

**算法 1. 柔性物体无振动搬运的 ILC**

1. 给定先验参数 $p^0$ 和扰动 $d^0$，求解 OCP 得到首轮控制输入 $u^1$。
2. 从 $i=1$ 开始，只要 $i\le i_{\max}$，就执行下列更新：
    - 施加 $u^i$，测量系统响应 $\tilde y^i$。
    - 学习步骤：用 $\tilde y^i,u^i,p^{i-1}$ 估计 $p^i$，再用 $\tilde y^i,u^i,p^i,d^{i-1}$ 估计 $d^i$。
    - 控制步骤：以 $p^i,d^i,u^i$ 为 OCP 的输入，求得下一轮控制 $u^{i+1}$。
    - 将 $i$ 加 1。

算法 1 从先验 $p^0,d^0$ 生成第一轮控制 $u^1$。随后交替采集系统响应与控制数据 $\tilde y^i,u^i$，学习参数模型与残余动力学 $p^i,d^i$，再计算用于无振动搬运的下一轮控制 $u^{i+1}$。

### 3.2 学习步骤

传统 ILC 从跟踪误差学习，以更新下一次输入。本文则使用当前实验数据 $u^i,\tilde y^i$，显式修正参数模型并学习残余动力学。

首先求解以下非线性最小二乘估计问题，得到模型参数 $p^i$：

$$\begin{aligned}
\min_{x,\theta_0,p}\quad &\sum_{k=0}^{N-1}\left[\|\tilde y_k^i-y_k^i\|_2^2+\underbrace{\|p\|_{V_1}^2}_{r_{p,1}}+\underbrace{\|p-p^{i-1}\|_{V_2}^2}_{r_{p,2}}\right] && (10a)\\
\text{约束}\quad &x_{k+1}=F(x_k,u_k^i,p),\quad k=0,\ldots,N-1 && (10b)\\
&y_k=H(x_k,u_k^i,p),\quad k=0,\ldots,N-1 && (10c)\\
&f_{p,\mathrm{eq}}(\bar q_0,\theta_0,p)=0 && (10d)\\
&x_0=[\bar q_0^\top\ \theta_0\ 0^\top\ \hat\tau_0\ \tau_{e,0}]^\top && (10e)\\
&p\in\mathcal P. && (10f)
\end{aligned}$$

$\mathcal P$ 为参数的可行集，$f_{p,\mathrm{eq}}(q,\theta,p):=f_p(q,0,\theta,0,p)$，$\theta_0$ 是摆的平衡位置。主要目标是最小化参数模型的预测误差。式（10b）和（10c）使用了式（9）的装置模型，此处忽略扰动 $d$。式（10a）包含两个正则项：$r_{p,1}$ 是 Tikhonov 正则项，也称岭回归（Boyd 和 Vandenberghe，2004，第 6.3.2 节），它改善问题的条件性，但会引入偏差；$r_{p,2}$ 限制相邻迭代间的参数变化，从而降低学习速率，增强对噪声等非重复成分的鲁棒性。

学习过程的第二步将参数模型无法描述的残余动力学表示为等效扰动 $d^i$。此时将模型参数固定为上一步估计的 $p^i$，求解以下估计问题：

$$\begin{aligned}
\min_{x,d}\quad &\sum_{k=0}^{N-1}\biggl[\|\tilde y_k^i-y_k^i\|_2^2+\underbrace{\|d_k\|_{w_1}^2}_{r_{d,1}}+ && (11a)\\
&\qquad\underbrace{\|d_k-d_k^{i-1}\|_{w_2}^2}_{r_{d,2}}\biggr]+\sum_{k=0}^{N-2}\underbrace{\|d_{k+1}-d_k\|_{w_3}^2}_{r_{d,3}} && (11b)\\
\text{约束}\quad &x_{k+1}=F(x_k,u_k^i,p^i,d_k),\quad k=0,\ldots,N-1 && (11c)\\
&y_k=H(x_k,u_k^i,p^i,d_k),\quad k=0,\ldots,N-1 && (11d)\\
&x_0=[\bar q_0^\top\ \theta_0^i\ 0^\top\ \hat\tau_0^i\ \tau_{e,0}^i]^\top . && (11e)
\end{aligned}$$

与式（10）类似，在最小化预测误差的主目标中加入正则项。$r_{d,1}$ 惩罚扰动幅值，避免 $d_k$ 过大。$r_{d,2}$ 调节学习速率并改善鲁棒性。式（11b）的 $r_{d,3}$ 惩罚扰动随时间的变化，相当于对扰动估计施加低通滤波效果，增强对测量噪声和过程噪声的鲁棒性（Boyd 和 Vandenberghe，2004，第 6.3.2 节）。这里按正文解释将式（11a）的扰动幅值项记为 $r_{d,1}$，原 PDF 该处印为 $r_{d,2}$。

### 3.3 控制步骤

无振动搬运任务是让连接在末端的柔性梁在两个静止位姿之间进行 PTP 运动。初始静止位姿由 $\bar q_0,\bar\theta_0$ 决定，末端的最终静止位姿 $\bar p_{b,f},\bar R_{b,f}$ 由 $\bar q_f$ 决定，对应的摆平衡位置为 $\bar\theta_f$。利用当前已经学习到的 $p^i,d^i$，求解以下 OCP，计算下一轮前馈关节加速度 $u^{i+1}$：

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

$\tau_k=\tau_{b,z,k}+d_k$ 是加入等效扰动后的摆反作用力矩预测。$e_O(\cdot)\in\mathbb R^3$ 用于计算两个坐标系的姿态误差（Sciavicco 和 Siciliano，2001，第 3 章）。$\mathcal X,\mathcal U,\mathcal J$ 分别是状态、控制以及控制变化率的可行集。式（12b）的 $u_k^i$ 按原文保留。机械臂在控制时域内完成运动，式（12a）中的控制时域代价 $\phi_c$ 用来约束机械臂运动：

$$\begin{aligned}
\phi_c(\cdot)={}&\sum_{k=0}^{N_c}\|x_k-x_0\|_Q^2+\sum_{k=0}^{N_c-1}\|u_k\|_{R_1}^2\\
&+\sum_{k=0}^{N_c-2}\|u_{k+1}-u_k\|_{R_2}^2 .
\end{aligned}\tag{13}$$

权重为 $Q\in\mathbb R^{n_x\times n_x}$、$R_1,R_2\in\mathbb R^{n_{\mathrm{dof}}\times n_{\mathrm{dof}}}$。式（13）惩罚状态偏离初始值、输入幅值及相邻输入变化，以限制机械臂不必要的运动与急动度。作者还考虑从 $N_c$ 到 $N_p$ 的延长预测时域。在此时域内，按式（12f）将控制置零，用式（12a）中的预测时域代价惩罚运动结束后的残余振动：

$$\begin{aligned}
\phi_p(\cdot)=\sum_{k=N_c}^{N_p-1}\gamma^k\Big[
&\underbrace{\rho_1\|\theta_k-\bar\theta_f\|_1}_{o_1}+
\underbrace{\rho_2\|\dot\theta_k\|_1}_{o_2}\\
&+\underbrace{\rho_3\|\tau_k-\bar\tau_f\|_1}_{o_3}\Big].
\end{aligned}\tag{14}$$

通过 $\theta_k,\dot\theta_k,\tau_k$ 表征残余振动，式（14）分别用 $\rho_1,\rho_2,\rho_3$ 对这三个量的偏差加权。$o_1$ 和 $o_2$ 惩罚参数模型所预测的残余振动，使运动结束后摆角趋近于平衡位置 $\bar\theta_f$ 并使摆角速度趋近于零。力矩项 $o_3$ 则惩罚由式（12c）预测的残余振动，该预测已纳入由 $d_k^i$ 描述的残余动力学。要实现抑振，$\tau_k$ 应等于平衡反作用力矩，原文将其写作 $\bar\tau_f=-k\theta_f+\frac{1}{N_p-N}\sum_{k=N}^{N_p-1}d_k$。式（14）的各项均使用促进稀疏性的 $\ell_1$ 范数，并以 $\gamma>1$ 进行指数加权，目的是让机械臂完成运动后尽早达到零残余振动，即尽量接近时刻 $N_c$。Verschueren 等（2018）的时间最优模型预测控制也采用了类似策略。此处按式（14）将力矩项标为 $o_3$，原文紧随公式的叙述将其写作 $o_1$。

### 3.4 数值实现

本文在 CasADi（Andersson 等，2019）中使用多重打靶法（multiple shooting），将式（10）、（11）和（12）表述为非线性规划，并使用实现内点法的 IPOPT（Wächter 和 Biegler，2006）求解。上述问题需要末端执行器的速度和加速度，即一阶与二阶运动学量。我们从递归牛顿–欧拉算法的前向递推中获得这些量。与算法微分相比，该做法能够利用运动学模型的稀疏性。这些高效的运动学及其导数计算函数通过 Pinocchio（Carpentier 等，2019）生成。代码见[作者的 GitHub 仓库](https://github.com/danieleR3/beam_handling_ilc)。

## 4. 实验

本节介绍实验装置、搬运任务和 ILC 设置，随后验证所提方法并与现有方案比较。

### 4.1 装置描述

实验装置包括一台 7 自由度 Franka Emika Panda 机械臂，以及一根刚性固定在末端执行器上的柔性梁。梁的尺寸为 $60\times6\times0.1\,\mathrm{cm}$，材料为 316L 不锈钢，原文给出的密度为 $\rho=6.3\,\mathrm{g/cm^3}$，抗弯刚度为 $EI=1.267\,\mathrm{N\,m^2}$。装置的实际输入是对关节加速度 $u^i$ 积分所得的参考关节速度 $\dot q_r(t)$。装置以 1 kHz 输出关节位置 $q(t)$、关节速度 $\dot q(t)$ 和第 2.3 节所述的经滤波外部力矩估计 $\hat\tau_{\mathrm{ext}}(t)$。

### 4.2 任务定义与 ILC 设置

为展示 ILC 的运行和效果，设置以下搬运任务：从 $q_0=[-\pi/2,-\pi/6,0,-2\pi/3,0,\pi/2,\pi/4]^\top$ 出发，在 0.48 s 内让末端执行器相对于基坐标系 $\{0\}$ 平移 $[0.20\ 0\ {-0.20}]^\top\,\mathrm m$。ILC 的初始参数 $p^0$ 根据梁的材料特性解析获得，具体方法见 Sakawa 等（1985），初始扰动为 $d^0=0$。式（10）、（11）的估计时域包含 $N=240$ 个采样点，积分步长为 $6\times10^{-3}\,\mathrm s$。式（12）的控制时域与预测时域分别包含 $N_c=48$ 和 $N_p=144$ 个采样点，积分步长为 $10^{-2}\,\mathrm s$。

将所提 ILC 方法与 Mamedov 等（2022）的基线比较。该基线可视为式（12）只考虑参数模型时的特例。基线的模型参数通过数据驱动方法估计，需额外开展若干专门实验。

为量化实验性能，本文用零均值残余振动绝对值的归一化积分作为指标。残余振动指机械臂停止运动后仍持续的振动。

$$V=\frac{1}{N_r}\sum_{k=N}^{N+N_r}\left|\hat\tau-\bar{\hat\tau}\right|.\tag{15}$$

其中 $\bar{\hat\tau}$ 是 $\hat\tau$ 的平均值，$N_r$ 是足够长的一段时间内的采样点数。若存在明显振动，该时段应覆盖多个振动周期。本文采用运动结束后额外 5 s 的时间窗。

### 4.3 验证

![图 2：预测输出与测量输出](assets/figures/fig-02.png)

**图 2.** 上：各轮 ILC 迭代中，式（12）预测输出与测量输出之间的误差范数。下：ILC 与 ILC-P 在第 10 次迭代的测量输出和预测输出。

![图 3：残余振动指标及力矩测量](assets/figures/fig-03.png)

**图 3.** 上：随 ILC 迭代变化的振动性能指标。下：ILC 和 ILC-P 各自第一轮与最后一轮，以及基线方案的测量力矩 $\hat\tau$ 中的残余振动。

所提 ILC 由参数模型和代表残余动力学的扰动组成。为了解其作用，我们实施算法 1（ILC），并与只学习参数、不估计残余动力学的设置（ILC-P，即 $d^i=0$）比较。图 2 显示，结合参数模型与扰动模型的 ILC 能更准确地预测输出，尤其是残余振动。这说明有必要学习残余动力学，并通过式（14）的延长预测时域代价加以利用。图 3 比较 ILC、ILC-P 与基线。上图展示残余振动随 ILC 迭代的变化。相较于采用解析模型的首轮实验，ILC 在短时间内便将残余振动降至接近零。ILC-P 相比初始实验也显著降低了振动，抑振效果与基线相当。ILC 和 ILC-P 都利用任务执行过程中的数据学习模型参数，而基线需要在执行任务前进行专门实验。[查看实验演示](https://youtu.be/c8vi91NDlkg)。

## 5. 结论

本文提出一种 ILC 算法，使机械臂能够无振动地搬运柔性物体。在梁搬运任务可重复执行的假设下，本研究延续了 Mamedov 等（2022）的工作。我们建立了柔性物体诱发外部力矩的测量模型，并考虑机械臂软件造成的估计误差，使系统无需借助外部感知传感器即可学习参数模型与残余动力学。该算法引入 PTP 最优控制策略，同时处理残余振动、非线性运动学及机械臂的物理限制。实验得到验证，与已有先进方法相比，残余振动约降至三分之一，主要得益于对残余动力学的估计和利用。这项研究可为学习 PTP 运动原语提供一种方案，用于执行更具挑战性、也更符合工业需求的搬运任务。

## 参考文献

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
