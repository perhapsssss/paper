const grid=document.getElementById('paperGrid');
const search=document.getElementById('search');
const filters=document.getElementById('filters');
let papers=[];
let activeTag='全部';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function card(p,i){return `<article class="card"><a href="${esc(p.reader)}" aria-label="阅读：${esc(p.title)}"><div class="card-visual"><span class="card-number">NO. ${String(i+1).padStart(2,'0')}</span>${p.cover ? `<img src="${esc(p.cover)}" alt="论文图表预览" loading="lazy">` : '<span>arXiv</span>'}</div></a><div class="card-body"><div class="card-meta"><span>${esc(p.venue)}</span><span>${esc(p.year)}</span></div><h3>${esc(p.title)}</h3><p class="original-title">${esc(p.title_original)}</p><p class="card-abstract">${esc(p.abstract)}</p><div class="tag-row">${(p.tags||[]).map(t=>`<span class="tag">${esc(t)}</span>`).join('')}</div>${quickRead(p)}</div><div class="card-foot"><a href="${esc(p.reader)}"><span>${p.external ? '打开 arXiv 原文' : '打开阅读页 · '+esc(p.status)}</span><span>↗</span></a>${p.pdf?`<a href="${esc(p.pdf)}" target="_blank" rel="noopener">原文 PDF ↗</a>`:''}</div></article>`}
function draw(){setQuickRead(null);const q=search.value.trim().toLowerCase();const shown=papers.filter(p=>(activeTag==='全部'||p.tags.includes(activeTag))&&(!q||[p.title,p.title_original,p.authors.join(' '),p.abstract,...p.tags].join(' ').toLowerCase().includes(q)));grid.innerHTML=shown.map(p=>card(p,papers.indexOf(p))).join('');document.getElementById('empty').hidden=shown.length>0;document.getElementById('paperCount').textContent=String(papers.length).padStart(2,'0');document.getElementById('allCount').textContent=papers.length;}
function makeFilters(){const tags=[...new Set(papers.flatMap(p=>p.tags||[]))];filters.innerHTML=`<button class="filter active" data-tag="全部">全部 <span id="allCount">${papers.length}</span></button>`+tags.map(t=>`<button class="filter" data-tag="${esc(t)}">${esc(t)} <span>${papers.filter(p=>p.tags.includes(t)).length}</span></button>`).join('');filters.addEventListener('click',e=>{const b=e.target.closest('button[data-tag]');if(!b)return;activeTag=b.dataset.tag;filters.querySelectorAll('.filter').forEach(x=>x.classList.toggle('active',x===b));draw();});}
search.addEventListener('input',draw);

function quickRead(paper) {
  const summary = paperSummaries[paper.id];
  if (!summary) return '';

  const panelId = 'quick-read-' + esc(paper.id);
  return '<div class="quick-read">'
    + '<button type="button" class="quick-read-button" aria-expanded="false" aria-controls="' + panelId + '">论文速读</button>'
    + '<dl class="quick-read-panel" id="' + panelId + '" hidden>'
    + '<dt>研究问题</dt><dd>' + esc(summary.problem) + '</dd>'
    + '<dt>采用方法</dt><dd>' + esc(summary.method) + '</dd>'
    + '<dt>创新与结果</dt><dd>' + esc(summary.contribution) + '</dd>'
    + '</dl></div>';
}

let openQuickRead = null;
let pinnedQuickRead = false;

function setQuickRead(next, pinned = false) {
  if (openQuickRead && openQuickRead !== next) {
    openQuickRead.querySelector('button').setAttribute('aria-expanded', 'false');
    openQuickRead.querySelector('.quick-read-panel').hidden = true;
  }
  if (next) {
    next.querySelector('button').setAttribute('aria-expanded', 'true');
    next.querySelector('.quick-read-panel').hidden = false;
  }
  openQuickRead = next;
  pinnedQuickRead = pinned;
}

grid.addEventListener('pointerover', event => {
  if (event.pointerType !== 'mouse' || pinnedQuickRead) return;
  const trigger = event.target.closest('.quick-read-button');
  if (trigger) setQuickRead(trigger.closest('.quick-read'));
});

grid.addEventListener('pointerout', event => {
  if (event.pointerType !== 'mouse' || pinnedQuickRead || !openQuickRead) return;
  if (openQuickRead.contains(event.target) && !openQuickRead.contains(event.relatedTarget)) {
    setQuickRead(null);
  }
});

document.addEventListener('click', event => {
  const trigger = event.target.closest('.quick-read-button');
  if (trigger) {
    const widget = trigger.closest('.quick-read');
    setQuickRead(openQuickRead === widget && pinnedQuickRead ? null : widget, true);
  } else if (openQuickRead && !openQuickRead.contains(event.target)) {
    setQuickRead(null);
  }
});

document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && openQuickRead) {
    if (openQuickRead.contains(document.activeElement)) {
      openQuickRead.querySelector('button').focus();
    }
    setQuickRead(null);
  }
});

// Keep the directory available when index.html is opened directly from disk.
// papers.json remains the canonical editable catalog for the local-server mode.
const embeddedPapers=[
  {id:'humanoid-nonlinear-state-estimation',title:'人形机器人非线性状态估计框架',title_original:'A nonlinear state estimation framework for humanoid robots',authors:['Jingchao Li','Zhaohui Yuan','Sheng Dong','Jingqin Zhang','Jianrui Zhang'],year:2022,venue:'Robotics and Autonomous Systems 153, 104100',doi:'10.1016/j.robot.2022.104100',tags:['人形机器人','状态估计','DLKF','IEKF'],abstract:'提出融合 IMU、关节编码器和足底 FSR 的非线性状态估计框架，使用 DLKF 补偿模型误差，并用 IEKF 估计浮动基座运动学。',project:'papers/humanoid-nonlinear-state-estimation',reader:'papers/humanoid-nonlinear-state-estimation/translation-reading.html',pdf:'papers/humanoid-nonlinear-state-estimation/original.pdf',cover:'papers/humanoid-nonlinear-state-estimation/assets/figures/fig-14.png',status:'已完成'}
,
  {id:'contact-aided-inekf',title:'接触辅助不变扩展卡尔曼滤波：机器人状态估计',title_original:'Contact-Aided Invariant Extended Kalman Filtering for Robot State Estimation',authors:['Ross Hartley','Maani Ghaffari','Ryan M. Eustice','Jessy W. Grizzle'],year:2019,venue:'arXiv:1904.09251v2',doi:'10.48550/arXiv.1904.09251',tags:['腿式机器人','状态估计','InEKF','李群','接触辅助导航'],abstract:'提出接触辅助不变扩展卡尔曼滤波器，融合 IMU、接触与正向运动学估计机器人位姿、速度及接触点，并通过 Cassie 仿真和实验验证收敛性能。',project:'papers/contact-aided-inekf',reader:'papers/contact-aided-inekf/translation-reading.html',pdf:'papers/contact-aided-inekf/original.pdf',cover:'papers/contact-aided-inekf/assets/figures/fig-01.png',status:'已完成'},
  {id:'sim-to-real-box-loco-manipulation',title:'人形机器人箱体移动操作的仿真到现实学习',title_original:'Sim-to-Real Learning for Humanoid Box Loco-Manipulation',authors:['Jeremy Dao','Helei Duan','Alan Fern'],year:2023,venue:'arXiv:2310.03191v1',doi:'10.48550/arXiv.2310.03191',tags:['人形机器人','移动操作','强化学习','sim-to-real','Digit'],abstract:'为 Digit 学习五项箱体搬运技能：行走、站立、拾取、抱箱行走和抱箱站立，并在仿真中训练后迁移到实机。',project:'papers/sim-to-real-box-loco-manipulation',reader:'papers/sim-to-real-box-loco-manipulation/translation-reading.html',pdf:'papers/sim-to-real-box-loco-manipulation/original.pdf',cover:'papers/sim-to-real-box-loco-manipulation/assets/figures/fig-01.png',status:'已完成'},
  {id:'robust-dynamic-locomotion-wblc',title:'通过强化学习与新型全身控制器实现鲁棒动态行走',title_original:'Robust Dynamic Locomotion via Reinforcement Learning and Novel Whole Body Controller',authors:['Donghyun Kim','Jaemin Lee','Luis Sentis'],year:2017,venue:'arXiv:1708.02205v1',doi:'10.48550/arXiv.1708.02205',tags:['双足机器人','强化学习','WBLC','步态规划','抗扰控制'],abstract:'结合强化学习相空间规划与 WBLC 全身控制，实现 Valkyrie 的动态转向和大推力恢复；在仿真中验证最高 520 N、0.1 秒推力扰动下的鲁棒性。',project:'papers/robust-dynamic-locomotion-wblc',reader:'papers/robust-dynamic-locomotion-wblc/translation-reading.html',pdf:'papers/robust-dynamic-locomotion-wblc/original.pdf',cover:'papers/robust-dynamic-locomotion-wblc/assets/figures/fig-01.png',status:'已完成'}
,
  {id:'dropo-offline-domain-randomization',title:'DROPO：利用离线域随机化实现仿真到现实迁移',title_original:'DROPO: Sim-to-Real Transfer with Offline Domain Randomization',authors:['Gabriele Tiboni','Karol Arndt','Ville Kyrki'],year:2023,venue:'Robotics and Autonomous Systems 166, 104432',doi:'10.1016/j.robot.2023.104432',tags:['机器人学习','仿真到现实','域随机化','强化学习','离线学习'],abstract:'提出 DROPO，利用预先采集的离线轨迹，通过似然目标同时估计动力学参数均值与方差；在 Hopper、冰球滑动和 Panda 推箱任务中评估分布恢复、未建模效应补偿及零样本迁移。',project:'papers/dropo-offline-domain-randomization',reader:'papers/dropo-offline-domain-randomization/translation-reading.html',pdf:'papers/dropo-offline-domain-randomization/original.pdf',cover:'papers/dropo-offline-domain-randomization/assets/figures/fig-01.png',status:'已完成'}
];

embeddedPapers.push({id:'dbhl-narrow-terrain-whole-body-locomotion',title:'人形机器人在狭窄地形上的全身运动：动态平衡与强化学习',title_original:'Humanoid Whole-Body Locomotion on Narrow Terrain via Dynamic Balance and Reinforcement Learning',authors:['Weiji Xie','Chenjia Bai','Jiyuan Shi','Junkai Yang','Yunfei Ge','Weinan Zhang','Xuelong Li'],year:2025,venue:'arXiv:2502.17219v2',doi:'10.48550/arXiv.2502.17219',tags:['人形机器人','动态平衡','强化学习','全身控制','ZMP'],abstract:'提出 DBHL 全身运动框架，通过 ZMP 奖励、角动量正则化和奖励向量化，使 Unitree H1-2 仅凭本体感知通过狭窄地形并抵抗扰动。',project:'papers/dbhl-narrow-terrain-whole-body-locomotion',reader:'papers/dbhl-narrow-terrain-whole-body-locomotion/translation-reading.html',pdf:'papers/dbhl-narrow-terrain-whole-body-locomotion/original.pdf',cover:'papers/dbhl-narrow-terrain-whole-body-locomotion/assets/figures/fig-01.png',status:'已完成'});

embeddedPapers.push({"id": "flexible-object-handling-ilc", "title": "使用学习控制实现机械臂无振动搬运柔性物体", "title_original": "Vibration Free Flexible Object Handling with a Robot Manipulator Using Learning Control", "authors": ["Daniele Ronzani", "Shamil Mamedov", "Jan Swevers"], "year": 2022, "venue": "arXiv:2211.11076v1", "doi": "10.48550/arXiv.2211.11076", "tags": ["机械臂", "迭代学习控制", "柔性物体", "振动抑制", "最优控制"], "abstract": "使用机械臂自身的力矩估计学习柔性梁的模型参数和残余动力学，再优化点到点轨迹，以减小运动停止后的振动。", "project": "papers/flexible-object-handling-ilc", "reader": "papers/flexible-object-handling-ilc/translation-reading.html", "pdf": "papers/flexible-object-handling-ilc/original.pdf", "cover": "papers/flexible-object-handling-ilc/assets/figures/fig-01.png", "status": "已完成"});

embeddedPapers.push(...[{"title": "用深度强化学习规划柔性机械臂运动并以偏微分方程控制", "title_original": "Deep Reinforcement Learning-Based Motion Planning and PDE Control for Flexible Manipulators", "authors": ["Amir Hossein Barjini", "Seyed Adel Alizadeh Kolagar", "Sadeq Yaqubi", "Jouni Mattila"], "year": 2025, "doi": "10.48550/arXiv.2506.08639", "tags": ["深度强化学习", "偏微分方程", "柔性机械臂", "振动抑制"], "id": "flexible-manipulator-drl-pde", "venue": "arXiv:2506.08639v1", "abstract": "用软演员–评论家算法规划低振动轨迹，再由非线性 PDE 控制器执行跟踪。", "reader": "papers/flexible-manipulator-drl-pde/translation-reading.html", "project": "papers/flexible-manipulator-drl-pde", "pdf": "papers/flexible-manipulator-drl-pde/original.pdf", "cover": "papers/flexible-manipulator-drl-pde/assets/figures/fig-01-1.png", "status": "中文译读", "external": false}, {"title": "柔性机械臂抑振的数据驱动输入整形", "title_original": "Data Driven Approach to Input Shaping for Vibration Suppression in a Flexible Robot Arm", "authors": ["Jarkko Kotaniemi", "Janne Saukkoriipi", "Shuai Li", "Markku Suomalainen"], "year": 2025, "doi": "10.48550/arXiv.2506.14405", "tags": ["数据驱动", "输入整形", "柔性机械臂", "振动抑制"], "id": "flexible-arm-data-driven-input-shaping", "venue": "arXiv:2506.14405v1", "abstract": "沿关节姿态插值振动模态频率，为 3D 打印柔性机械臂设置输入整形参数。", "reader": "papers/flexible-arm-data-driven-input-shaping/translation-reading.html", "project": "papers/flexible-arm-data-driven-input-shaping", "pdf": "papers/flexible-arm-data-driven-input-shaping/original.pdf", "cover": "papers/flexible-arm-data-driven-input-shaping/assets/figures/fig-01-1.png", "status": "中文译读", "external": false}, {"title": "机械臂搬运柔性梁的最优开环策略", "title_original": "An optimal open-loop strategy for handling a flexible beam with a robot manipulator", "authors": ["Shamil Mamedov", "Alejandro Astudillo", "Daniele Ronzani", "Wilm Decré", "Jean-Philippe Noël", "Jan Swevers"], "year": 2022, "doi": "10.48550/arXiv.2210.00578", "tags": ["开环控制", "最优控制", "柔性梁", "振动抑制"], "id": "flexible-beam-open-loop-control", "venue": "arXiv:2210.00578v1", "abstract": "用等效摆描述柔性梁，通过考虑机械臂约束的最优开环轨迹减小残余振动。", "reader": "papers/flexible-beam-open-loop-control/translation-reading.html", "project": "papers/flexible-beam-open-loop-control", "pdf": "papers/flexible-beam-open-loop-control/original.pdf", "cover": "papers/flexible-beam-open-loop-control/assets/figures/fig-01-1.png", "status": "中文译读", "external": false}, {"title": "基于物理信息神经网络的柔性单连杆机器人抑振输入整形", "title_original": "Physics-Informed Neural Network-Based Input Shaping for Vibration Suppression of Flexible Single-Link Robots", "authors": ["Tingfeng Li", "Tengfei Xiao"], "year": 2025, "doi": "10.3390/act14010014", "tags": ["物理信息神经网络", "输入整形", "柔性机械臂", "模态分析", "振动抑制"], "id": "flexible-single-link-pinn-input-shaping", "venue": "Actuators 14(1), 14", "abstract": "以物理方程与模态损失共同训练网络，求解单模态及多模态抑振的整形脉冲。", "reader": "papers/flexible-single-link-pinn-input-shaping/translation-reading.html", "project": "papers/flexible-single-link-pinn-input-shaping", "pdf": "papers/flexible-single-link-pinn-input-shaping/original.pdf", "cover": "papers/flexible-single-link-pinn-input-shaping/assets/figures/fig-01-1.jpg", "status": "中文译读", "external": false}]);

embeddedPapers.push({"id":"supermimic","title":"SuperMimic：用一个可微世界模型扩展人形机器人全身控制","title_original":"SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model","authors":["Qiayuan Liao","Yiyang Shao","Junfeng Long","Kevin Zakka","Roberto Horowitz","Pieter Abbeel","Koushil Sreenath"],"year":2026,"venue":"CoRL 2026 · Oral","doi":"10.48550/arXiv.2610.28480","tags":["人形机器人","强化学习","全身控制","世界模型","动作跟踪","sim-to-real"],"abstract":"用标准仿真采集数据，训练一个可微动力学模型；在模型中做短时预测并反传更新跟踪策略，以更少算力覆盖大型动作库，并迁移到 Unitree G1。","project":"papers/supermimic","reader":"papers/supermimic/translation-reading.html","pdf":"https://arxiv.org/pdf/2610.28480v3","cover":"papers/supermimic/assets/figures/training-loop.svg","status":"中文解读","external":false});

embeddedPapers.push(...[{"id":"terrain-grounded-imagination","title":"地形约束的想象训练：用世界模型训练感知式足式运动","title_original":"Terrain-Grounded Imagination: A Recipe for Training Perceptive Legged Locomotion through a World Model","authors":["Matthias Heyrman","Marco Hutter"],"year":2026,"venue":"arXiv 预印本 · cs.RO","tags":["强化学习","世界模型","人形机器人","四足机器人","地形感知","sim-to-real"],"abstract":"让世界模型只学习机器人面对地形时的动态响应，用已知地形几何提供感知、奖励与终止信号；在支撑不足的落脚处停止回报反传，并与物理仿真中的 PPO 比较。","doi":"10.48550/arXiv.2611.41771","project":"papers/terrain-grounded-imagination","reader":"papers/terrain-grounded-imagination/translation-reading.html","pdf":"https://arxiv.org/pdf/2611.41771v1","cover":"papers/terrain-grounded-imagination/assets/figures/method-overview.svg","status":"中文详读","external":false},{"id":"luban","title":"LuBan：融合对抗式自然步态先验的四足动力学反传控制","title_original":"LuBan: Learned-Dynamics Unrolled Backpropagation with Adversarial Natural-Gait Priors for Quadruped Locomotion","authors":["Leihong Xu","Kun Zhang","Zhaoyang Cai","Lei Zhang"],"year":2026,"venue":"arXiv 预印本 · cs.RO","tags":["四足机器人","强化学习","世界模型","步态控制","Sim-to-Real"],"abstract":"少量固定高度的步态示范如何约束协调性，又不锁死步幅和躯干高度？LuBan 在 PPO 初始化之上，以残差世界模型展开轨迹，并联合处理风格、接触和地形梯度。","doi":"10.48550/arXiv.2612.08572","project":"papers/luban","reader":"papers/luban/translation-reading.html","pdf":"https://arxiv.org/pdf/2612.08572v1","cover":"papers/luban/assets/figures/method-overview.svg","status":"中文详读","external":false},{"id":"fastdsac","title":"FastDSAC：面向高维人形控制的最大熵强化学习","title_original":"FastDSAC: Unlocking the Potential of Maximum Entropy RL in High-Dimensional Humanoid Control","authors":["Jun Xue","Junze Wang","Shanze Wang","Xinming Zhang","Yanjun Chen","Wei Zhang"],"year":2026,"venue":"NeurIPS 2026 · Poster","tags":["人形机器人","强化学习","最大熵强化学习","分布式价值估计","Sim-to-Real"],"abstract":"FastDSAC 用逐维熵调节分配高维动作的探索噪声，用连续高斯评论家估计回报分布。在 35 项仿真任务中对照确定性与随机策略基线，并在 Unitree G1 上验证两类策略的零样本迁移。","doi":"10.48550/arXiv.2603.12612","project":"papers/fastdsac","reader":"papers/fastdsac/translation-reading.html","pdf":"https://arxiv.org/pdf/2603.12612v2","cover":"papers/fastdsac/assets/figures/method-overview.svg","status":"中文详读","external":false}]);

fetch('papers.json').then(r=>{if(!r.ok)throw Error('papers.json unavailable');return r.json()}).then(data=>{papers=data;makeFilters();draw()}).catch(()=>{papers=embeddedPapers;makeFilters();draw()});
