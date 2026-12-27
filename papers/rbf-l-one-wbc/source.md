# An RBF-L1-WBC Approach for Bipedal Wheeled Robots

Renyi Zhou, Yisheng Guan, Xiaoqun Chen, Haobin Zhu, Qianwen Cao, Guangcai Ma, Tie Zhang, Shouyan Chen · [原文](https://www.mdpi.com/2075-1702/14/2/229) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1M213-282.png"><img src="assets/facsimile/1M213-282.png" alt="原文 · PDF 第 1 页" width="1421" height="242" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## Abstract

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1M310-485.png"><img src="assets/facsimile/1M310-485.png" alt="原文 · PDF 第 1 页" width="1421" height="613" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1M489-540.png"><img src="assets/facsimile/1M489-540.png" alt="原文 · PDF 第 1 页" width="1421" height="179" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L598-760.png"><img src="assets/facsimile/1L598-760.png" alt="原文 · PDF 第 1 页" width="442" height="567" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## 1. Introduction

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1M578-764.png"><img src="assets/facsimile/1M578-764.png" alt="原文 · PDF 第 1 页" width="1421" height="651" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2M76-793.png"><img src="assets/facsimile/2M76-793.png" alt="原文 · PDF 第 2 页" width="1421" height="2510" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3M76-192.png"><img src="assets/facsimile/3M76-192.png" alt="原文 · PDF 第 3 页" width="1421" height="406" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a> · <a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a> · <a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

## 2. Robot Modeling and Problem Specification

### 2.1. Robotic Model

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3M237-294.png"><img src="assets/facsimile/3M237-294.png" alt="原文 · PDF 第 3 页" width="1421" height="200" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/3W295-441.png"><img src="assets/facsimile/3W295-441.png" alt="图1 与原图注 · PDF 第 3 页" width="687" height="475" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3M451-486.png"><img src="assets/facsimile/3M451-486.png" alt="原文 · PDF 第 3 页" width="1421" height="123" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/3M492-627.png"><img src="assets/facsimile/3M492-627.png" alt="表1 · PDF 第 3 页" width="1389" height="443" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3M632-765.png"><img src="assets/facsimile/3M632-765.png" alt="原文 · PDF 第 3 页" width="1421" height="466" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4M76-133.png"><img style="width:min(100%,595px)" src="assets/facsimile/4M76-133.png" alt="式1 · PDF 第 4 页" width="1082" height="163" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4M133-166.png"><img src="assets/facsimile/4M133-166.png" alt="原文 · PDF 第 4 页" width="1421" height="116" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4M166-198.png"><img style="width:min(100%,451px)" src="assets/facsimile/4M166-198.png" alt="式2 · PDF 第 4 页" width="820" height="94" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4M198-398.png"><img src="assets/facsimile/4M198-398.png" alt="原文 · PDF 第 4 页" width="1421" height="700" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/4W398-547.png"><img src="assets/facsimile/4W398-547.png" alt="图2 与原图注 · PDF 第 4 页" width="973" height="493" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4M558-604.png"><img src="assets/facsimile/4M558-604.png" alt="原文 · PDF 第 4 页" width="1421" height="161" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4M604-627.png"><img style="width:min(100%,433px)" src="assets/facsimile/4M604-627.png" alt="式3 · PDF 第 4 页" width="788" height="50" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4M627-759.png"><img src="assets/facsimile/4M627-759.png" alt="原文 · PDF 第 4 页" width="1421" height="463" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5M76-149.png"><img style="width:min(100%,669px)" src="assets/facsimile/5M76-149.png" alt="式4 · PDF 第 5 页" width="1217" height="218" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5M149-294.png"><img src="assets/facsimile/5M149-294.png" alt="原文 · PDF 第 5 页" width="1421" height="508" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<small>译注</small>

### 2.2. LQR-Based Balance Control for Legged-Wheeled Robots

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5M317-363.png"><img src="assets/facsimile/5M317-363.png" alt="原文 · PDF 第 5 页" width="1421" height="162" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5M363-385.png"><img style="width:min(100%,435px)" src="assets/facsimile/5M363-385.png" alt="式5 · PDF 第 5 页" width="790" height="45" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5M386-403.png"><img src="assets/facsimile/5M386-403.png" alt="原文 · PDF 第 5 页" width="1421" height="60" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5M403-436.png"><img style="width:min(100%,476px)" src="assets/facsimile/5M403-436.png" alt="式6 · PDF 第 5 页" width="866" height="94" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5M436-498.png"><img src="assets/facsimile/5M436-498.png" alt="原文 · PDF 第 5 页" width="1421" height="217" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5M498-519.png"><img style="width:min(100%,419px)" src="assets/facsimile/5M498-519.png" alt="式7 · PDF 第 5 页" width="762" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5M519-538.png"><img src="assets/facsimile/5M519-538.png" alt="原文 · PDF 第 5 页" width="1421" height="67" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### 2.3. Leg Control of a Wheeled-Legged Robot Based on Virtual Model Control

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5M563-608.png"><img src="assets/facsimile/5M563-608.png" alt="原文 · PDF 第 5 页" width="1421" height="158" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/5W608-792.png"><img src="assets/facsimile/5W608-792.png" alt="图3 与原图注 · PDF 第 5 页" width="780" height="620" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M76-94.png"><img src="assets/facsimile/6M76-94.png" alt="原文 · PDF 第 6 页" width="1421" height="63" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/6M94-114.png"><img style="width:min(100%,492px)" src="assets/facsimile/6M94-114.png" alt="式8 · PDF 第 6 页" width="895" height="47" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M114-189.png"><img src="assets/facsimile/6M114-189.png" alt="原文 · PDF 第 6 页" width="1421" height="263" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/6M189-251.png"><img style="width:min(100%,535px)" src="assets/facsimile/6M189-251.png" alt="式9 · PDF 第 6 页" width="972" height="195" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M251-312.png"><img src="assets/facsimile/6M251-312.png" alt="原文 · PDF 第 6 页" width="1421" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<small>译注</small>

### 2.4. Problem Description

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M337-439.png"><img src="assets/facsimile/6M337-439.png" alt="原文 · PDF 第 6 页" width="1421" height="358" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/6M439-460.png"><img style="width:min(100%,436px)" src="assets/facsimile/6M439-460.png" alt="式10 · PDF 第 6 页" width="793" height="45" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M460-550.png"><img src="assets/facsimile/6M460-550.png" alt="原文 · PDF 第 6 页" width="1421" height="315" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/6M550-585.png"><img style="width:min(100%,568px)" src="assets/facsimile/6M550-585.png" alt="式11 · PDF 第 6 页" width="1032" height="96" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M585-689.png"><img src="assets/facsimile/6M585-689.png" alt="原文 · PDF 第 6 页" width="1421" height="365" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

## 3. Control of a Two-Wheeled Legged Robot Utilizing RBF-L1 Adaptive-LQR and RBF-PID-VMC

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6M731-765.png"><img src="assets/facsimile/6M731-765.png" alt="原文 · PDF 第 6 页" width="1421" height="120" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7W73-165.png"><img src="assets/facsimile/7W73-165.png" alt="图4 与原图注 · PDF 第 7 页" width="1050" height="310" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7W168-399.png"><img src="assets/facsimile/7W168-399.png" alt="图5 与原图注 · PDF 第 7 页" width="1363" height="782" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### 3.1. Robot Balance Control Based on RBF-L1 Adaptive-LQR

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7M428-489.png"><img src="assets/facsimile/7M428-489.png" alt="原文 · PDF 第 7 页" width="1421" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### 3.1.1. RBF-Based LQR Control Parameter Tuning Method

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7M513-797.png"><img src="assets/facsimile/7M513-797.png" alt="原文 · PDF 第 7 页" width="1421" height="995" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8M76-138.png"><img src="assets/facsimile/8M76-138.png" alt="原文 · PDF 第 8 页" width="1421" height="217" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a> · <a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/8W138-281.png"><img src="assets/facsimile/8W138-281.png" alt="图6 与原图注 · PDF 第 8 页" width="1017" height="480" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8M292-663.png"><img src="assets/facsimile/8M292-663.png" alt="原文 · PDF 第 8 页" width="1421" height="1299" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/9W74-351.png"><img src="assets/facsimile/9W74-351.png" alt="图7 与原图注 · PDF 第 9 页" width="1183" height="958" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### 3.1.2. The L1-Augmented LQR Controller

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/9M378-522.png"><img src="assets/facsimile/9M378-522.png" alt="原文 · PDF 第 9 页" width="1421" height="504" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/9W522-723.png"><img src="assets/facsimile/9W522-723.png" alt="图8 与原图注 · PDF 第 9 页" width="1354" height="672" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/9M730-795.png"><img src="assets/facsimile/9M730-795.png" alt="原文 · PDF 第 9 页" width="1421" height="228" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M76-109.png"><img style="width:min(100%,503px)" src="assets/facsimile/10M76-109.png" alt="式12 · PDF 第 10 页" width="914" height="82" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M109-225.png"><img src="assets/facsimile/10M109-225.png" alt="原文 · PDF 第 10 页" width="1421" height="407" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M225-245.png"><img style="width:min(100%,570px)" src="assets/facsimile/10M225-245.png" alt="式13 · PDF 第 10 页" width="1037" height="50" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M245-276.png"><img src="assets/facsimile/10M245-276.png" alt="原文 · PDF 第 10 页" width="1421" height="109" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M276-361.png"><img style="width:min(100%,538px)" src="assets/facsimile/10M276-361.png" alt="式14 · PDF 第 10 页" width="978" height="282" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M361-438.png"><img src="assets/facsimile/10M361-438.png" alt="原文 · PDF 第 10 页" width="1421" height="270" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M438-458.png"><img style="width:min(100%,477px)" src="assets/facsimile/10M438-458.png" alt="式15 · PDF 第 10 页" width="867" height="51" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M458-492.png"><img src="assets/facsimile/10M458-492.png" alt="原文 · PDF 第 10 页" width="1421" height="119" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M492-526.png"><img style="width:min(100%,480px)" src="assets/facsimile/10M492-526.png" alt="式16 · PDF 第 10 页" width="873" height="98" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M526-564.png"><img src="assets/facsimile/10M526-564.png" alt="原文 · PDF 第 10 页" width="1421" height="133" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M564-598.png"><img style="width:min(100%,487px)" src="assets/facsimile/10M564-598.png" alt="式17 · PDF 第 10 页" width="885" height="99" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M598-652.png"><img src="assets/facsimile/10M598-652.png" alt="原文 · PDF 第 10 页" width="1421" height="189" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M652-675.png"><img style="width:min(100%,413px)" src="assets/facsimile/10M652-675.png" alt="式18 · PDF 第 10 页" width="751" height="45" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

### 3.1.3. Stability Analysis

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10M705-749.png"><img src="assets/facsimile/10M705-749.png" alt="原文 · PDF 第 10 页" width="1421" height="155" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10M749-783.png"><img style="width:min(100%,119px)" src="assets/facsimile/10M749-783.png" alt="式19 · PDF 第 10 页" width="217" height="90" loading="lazy"></a><a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/11M76-149.png"><img style="width:min(100%,427px)" src="assets/facsimile/11M76-149.png" alt="式19 · PDF 第 11 页" width="776" height="217" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a> · <a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/11M149-196.png"><img src="assets/facsimile/11M149-196.png" alt="原文 · PDF 第 11 页" width="1421" height="165" loading="lazy"></a><span class="loc"><a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

### 3.1.4. LQR Control Strategy Enhanced by RBF-L1 Synergy

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/11M221-561.png"><img src="assets/facsimile/11M221-561.png" alt="原文 · PDF 第 11 页" width="1421" height="1191" loading="lazy"></a><span class="loc"><a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

### 3.2. RBF-PID Based Virtual Model Control for Robotic Legs

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/11M586-798.png"><img src="assets/facsimile/11M586-798.png" alt="原文 · PDF 第 11 页" width="1421" height="742" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/12M76-140.png"><img src="assets/facsimile/12M76-140.png" alt="原文 · PDF 第 12 页" width="1421" height="224" loading="lazy"></a><span class="loc"><a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a> · <a href="original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/12M140-181.png"><img style="width:min(100%,488px)" src="assets/facsimile/12M140-181.png" alt="式20 · PDF 第 12 页" width="887" height="124" loading="lazy"></a><span class="loc"><a href="original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/12M181-330.png"><img src="assets/facsimile/12M181-330.png" alt="原文 · PDF 第 12 页" width="1421" height="522" loading="lazy"></a><span class="loc"><a href="original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/12W330-601.png"><img src="assets/facsimile/12W330-601.png" alt="图9 与原图注 · PDF 第 12 页" width="1494" height="917" loading="lazy"></a><span class="loc"><a href="original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

### 3.3. Based Whole-Body Control Framework

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/12M630-719.png"><img src="assets/facsimile/12M630-719.png" alt="原文 · PDF 第 12 页" width="1421" height="312" loading="lazy"></a><span class="loc"><a href="original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/13W73-267.png"><img src="assets/facsimile/13W73-267.png" alt="图10 与原图注 · PDF 第 13 页" width="1295" height="651" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M278-295.png"><img src="assets/facsimile/13M278-295.png" alt="原文 · PDF 第 13 页" width="1421" height="60" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/13M295-320.png"><img style="width:min(100%,606px)" src="assets/facsimile/13M295-320.png" alt="式21 · PDF 第 13 页" width="1101" height="60" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M320-337.png"><img src="assets/facsimile/13M320-337.png" alt="原文 · PDF 第 13 页" width="1421" height="60" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/13M337-370.png"><img style="width:min(100%,474px)" src="assets/facsimile/13M337-370.png" alt="式22 · PDF 第 13 页" width="861" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M370-402.png"><img src="assets/facsimile/13M370-402.png" alt="原文 · PDF 第 13 页" width="1421" height="112" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/13M402-423.png"><img style="width:min(100%,460px)" src="assets/facsimile/13M402-423.png" alt="式23 · PDF 第 13 页" width="837" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M423-541.png"><img src="assets/facsimile/13M423-541.png" alt="原文 · PDF 第 13 页" width="1421" height="414" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<small>译注</small>

### 3.3.1. Dynamics Constraint Layer

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M565-597.png"><img src="assets/facsimile/13M565-597.png" alt="原文 · PDF 第 13 页" width="1421" height="113" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/13M597-617.png"><img style="width:min(100%,399px)" src="assets/facsimile/13M597-617.png" alt="式24 · PDF 第 13 页" width="725" height="42" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M617-651.png"><img src="assets/facsimile/13M617-651.png" alt="原文 · PDF 第 13 页" width="1421" height="120" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

### 3.3.2. Height Control Layer

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M675-690.png"><img src="assets/facsimile/13M675-690.png" alt="原文 · PDF 第 13 页" width="1421" height="53" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/13M690-760.png"><img style="width:min(100%,549px)" src="assets/facsimile/13M690-760.png" alt="式25 · PDF 第 13 页" width="998" height="235" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/13M760-796.png"><img src="assets/facsimile/13M760-796.png" alt="原文 · PDF 第 13 页" width="1421" height="126" loading="lazy"></a><span class="loc"><a href="original.pdf#page=13" target="_blank" rel="noopener">PDF 第 13 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M76-99.png"><img style="width:min(100%,399px)" src="assets/facsimile/14M76-99.png" alt="式26 · PDF 第 14 页" width="725" height="42" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M99-132.png"><img src="assets/facsimile/14M99-132.png" alt="原文 · PDF 第 14 页" width="1421" height="116" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M132-155.png"><img style="width:min(100%,482px)" src="assets/facsimile/14M132-155.png" alt="式27 · PDF 第 14 页" width="876" height="50" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M155-176.png"><img src="assets/facsimile/14M155-176.png" alt="原文 · PDF 第 14 页" width="1421" height="74" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.3. Horizontal Displacement Control of Leg Ends Relative to the Base Layer

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M198-229.png"><img src="assets/facsimile/14M198-229.png" alt="原文 · PDF 第 14 页" width="1421" height="109" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M229-310.png"><img style="width:min(100%,534px)" src="assets/facsimile/14M229-310.png" alt="式28 · PDF 第 14 页" width="970" height="259" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M310-344.png"><img src="assets/facsimile/14M310-344.png" alt="原文 · PDF 第 14 页" width="1421" height="119" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M344-363.png"><img style="width:min(100%,406px)" src="assets/facsimile/14M344-363.png" alt="式29 · PDF 第 14 页" width="739" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M363-386.png"><img src="assets/facsimile/14M363-386.png" alt="原文 · PDF 第 14 页" width="1421" height="81" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.4. Roll Angle Control Layer

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M409-439.png"><img src="assets/facsimile/14M409-439.png" alt="原文 · PDF 第 14 页" width="1421" height="106" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M439-528.png"><img style="width:min(100%,651px)" src="assets/facsimile/14M439-528.png" alt="式30 · PDF 第 14 页" width="1184" height="280" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M528-546.png"><img src="assets/facsimile/14M528-546.png" alt="原文 · PDF 第 14 页" width="1421" height="63" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M546-565.png"><img style="width:min(100%,399px)" src="assets/facsimile/14M546-565.png" alt="式31 · PDF 第 14 页" width="725" height="42" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M565-590.png"><img src="assets/facsimile/14M565-590.png" alt="原文 · PDF 第 14 页" width="1421" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.5. Anti-Scissoring Leg Control Layer

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M613-643.png"><img src="assets/facsimile/14M613-643.png" alt="原文 · PDF 第 14 页" width="1421" height="106" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M643-704.png"><img style="width:min(100%,558px)" src="assets/facsimile/14M643-704.png" alt="式32 · PDF 第 14 页" width="1015" height="197" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M704-737.png"><img src="assets/facsimile/14M704-737.png" alt="原文 · PDF 第 14 页" width="1421" height="116" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/14M737-756.png"><img style="width:min(100%,406px)" src="assets/facsimile/14M737-756.png" alt="式33 · PDF 第 14 页" width="739" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/14M756-780.png"><img src="assets/facsimile/14M756-780.png" alt="原文 · PDF 第 14 页" width="1421" height="84" loading="lazy"></a><span class="loc"><a href="original.pdf#page=14" target="_blank" rel="noopener">PDF 第 14 页 ↗</a></span>

### 3.3.6. Balance Control Layer

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M94-110.png"><img src="assets/facsimile/15M94-110.png" alt="原文 · PDF 第 15 页" width="1421" height="56" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/15M110-144.png"><img style="width:min(100%,480px)" src="assets/facsimile/15M110-144.png" alt="式34 · PDF 第 15 页" width="872" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/15M144-179.png"><img style="width:min(100%,478px)" src="assets/facsimile/15M144-179.png" alt="式35 · PDF 第 15 页" width="869" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M179-210.png"><img src="assets/facsimile/15M179-210.png" alt="原文 · PDF 第 15 页" width="1421" height="109" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/15M210-238.png"><img style="width:min(100%,438px)" src="assets/facsimile/15M210-238.png" alt="式36 · PDF 第 15 页" width="796" height="74" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M238-299.png"><img src="assets/facsimile/15M238-299.png" alt="原文 · PDF 第 15 页" width="1421" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/15M299-333.png"><img style="width:min(100%,498px)" src="assets/facsimile/15M299-333.png" alt="式37 · PDF 第 15 页" width="906" height="93" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M333-364.png"><img src="assets/facsimile/15M333-364.png" alt="原文 · PDF 第 15 页" width="1421" height="109" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/15M364-399.png"><img style="width:min(100%,570px)" src="assets/facsimile/15M364-399.png" alt="式38 · PDF 第 15 页" width="1037" height="93" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M399-572.png"><img src="assets/facsimile/15M399-572.png" alt="原文 · PDF 第 15 页" width="1421" height="606" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

## 4. Simulation and Experimentation

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M599-674.png"><img src="assets/facsimile/15M599-674.png" alt="原文 · PDF 第 15 页" width="1421" height="263" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

### 4.1. Simulation Section

### 4.1.1. LQR Controller Based on RBF Neural Network

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/15M715-776.png"><img src="assets/facsimile/15M715-776.png" alt="原文 · PDF 第 15 页" width="1421" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=15" target="_blank" rel="noopener">PDF 第 15 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/16W73-220.png"><img src="assets/facsimile/16W73-220.png" alt="图11 与原图注 · PDF 第 16 页" width="504" height="507" loading="lazy"></a><span class="loc"><a href="original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/16M231-402.png"><img src="assets/facsimile/16M231-402.png" alt="原文 · PDF 第 16 页" width="1421" height="599" loading="lazy"></a><span class="loc"><a href="original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/16W402-602.png"><img src="assets/facsimile/16W402-602.png" alt="图12 与原图注 · PDF 第 16 页" width="1014" height="665" loading="lazy"></a><span class="loc"><a href="original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a></span>

### 4.1.2. Robot Balance Control Based on L1-LQR

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/16M630-790.png"><img src="assets/facsimile/16M630-790.png" alt="原文 · PDF 第 16 页" width="1421" height="560" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/17M76-221.png"><img src="assets/facsimile/17M76-221.png" alt="原文 · PDF 第 17 页" width="1421" height="508" loading="lazy"></a><span class="loc"><a href="original.pdf#page=16" target="_blank" rel="noopener">PDF 第 16 页 ↗</a> · <a href="original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/17W221-413.png"><img src="assets/facsimile/17W221-413.png" alt="图13 与原图注 · PDF 第 17 页" width="1790" height="612" loading="lazy"></a><span class="loc"><a href="original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/17M424-541.png"><img src="assets/facsimile/17M424-541.png" alt="原文 · PDF 第 17 页" width="1421" height="410" loading="lazy"></a><span class="loc"><a href="original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/17W541-733.png"><img src="assets/facsimile/17W541-733.png" alt="图14 与原图注 · PDF 第 17 页" width="1802" height="614" loading="lazy"></a><span class="loc"><a href="original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/17M744-791.png"><img src="assets/facsimile/17M744-791.png" alt="原文 · PDF 第 17 页" width="1421" height="165" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/18M76-137.png"><img src="assets/facsimile/18M76-137.png" alt="原文 · PDF 第 18 页" width="1421" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=17" target="_blank" rel="noopener">PDF 第 17 页 ↗</a> · <a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<small>译注</small>

### 4.1.3. Simulation of Roll Angle Control for a Wheeled-Legged Robot Based on RBF-PID.

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/18M162-235.png"><img src="assets/facsimile/18M162-235.png" alt="原文 · PDF 第 18 页" width="1421" height="256" loading="lazy"></a><span class="loc"><a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/18W235-312.png"><img src="assets/facsimile/18W235-312.png" alt="图15 与原图注 · PDF 第 18 页" width="868" height="239" loading="lazy"></a><span class="loc"><a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/18W315-419.png"><img src="assets/facsimile/18W315-419.png" alt="图16 与原图注 · PDF 第 18 页" width="1066" height="340" loading="lazy"></a><span class="loc"><a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/18M430-490.png"><img src="assets/facsimile/18M430-490.png" alt="原文 · PDF 第 18 页" width="1421" height="210" loading="lazy"></a><span class="loc"><a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/18W490-669.png"><img src="assets/facsimile/18W490-669.png" alt="图17 与原图注 · PDF 第 18 页" width="1043" height="600" loading="lazy"></a><span class="loc"><a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a></span>

<small>译注</small>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/18W681-790.png"><img src="assets/facsimile/18W681-790.png" alt="表2 · PDF 第 18 页" width="1842" height="359" loading="lazy"></a><a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/19W73-139.png"><img src="assets/facsimile/19W73-139.png" alt="表2 · PDF 第 19 页" width="1842" height="209" loading="lazy"></a><span class="loc"><a href="original.pdf#page=18" target="_blank" rel="noopener">PDF 第 18 页 ↗</a> · <a href="original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/19M145-220.png"><img src="assets/facsimile/19M145-220.png" alt="原文 · PDF 第 19 页" width="1421" height="263" loading="lazy"></a><span class="loc"><a href="original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

### 4.1.4. Simulation of Wheeled-Legged Robot Control Based on RBF-L1-WBC

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/19M245-738.png"><img src="assets/facsimile/19M245-738.png" alt="原文 · PDF 第 19 页" width="1421" height="1726" loading="lazy"></a><span class="loc"><a href="original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/19M738-780.png"><img style="width:min(100%,445px)" src="assets/facsimile/19M738-780.png" alt="式39 · PDF 第 19 页" width="809" height="90" loading="lazy"></a><span class="loc"><a href="original.pdf#page=19" target="_blank" rel="noopener">PDF 第 19 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/20M76-206.png"><img src="assets/facsimile/20M76-206.png" alt="原文 · PDF 第 20 页" width="1421" height="455" loading="lazy"></a><span class="loc"><a href="original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/20M206-227.png"><img style="width:min(100%,530px)" src="assets/facsimile/20M206-227.png" alt="式40 · PDF 第 20 页" width="964" height="47" loading="lazy"></a><span class="loc"><a href="original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/20M227-246.png"><img src="assets/facsimile/20M227-246.png" alt="原文 · PDF 第 20 页" width="1421" height="67" loading="lazy"></a><span class="loc"><a href="original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/20W246-410.png"><img src="assets/facsimile/20W246-410.png" alt="图18 与原图注 · PDF 第 20 页" width="1818" height="527" loading="lazy"></a><span class="loc"><a href="original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/20W422-665.png"><img src="assets/facsimile/20W422-665.png" alt="表3 · PDF 第 20 页" width="1843" height="827" loading="lazy"></a><span class="loc"><a href="original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/20M672-790.png"><img src="assets/facsimile/20M672-790.png" alt="原文 · PDF 第 20 页" width="1421" height="413" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/21M76-403.png"><img src="assets/facsimile/21M76-403.png" alt="原文 · PDF 第 21 页" width="1421" height="1145" loading="lazy"></a><span class="loc"><a href="original.pdf#page=20" target="_blank" rel="noopener">PDF 第 20 页 ↗</a> · <a href="original.pdf#page=21" target="_blank" rel="noopener">PDF 第 21 页 ↗</a></span>

<small>译注</small>

### 4.1.5. Wheeled-Legged Robot Experiment

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/21M428-542.png"><img src="assets/facsimile/21M428-542.png" alt="原文 · PDF 第 21 页" width="1421" height="399" loading="lazy"></a><span class="loc"><a href="original.pdf#page=21" target="_blank" rel="noopener">PDF 第 21 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/21W542-784.png"><img src="assets/facsimile/21W542-784.png" alt="图19 与原图注 · PDF 第 21 页" width="1371" height="807" loading="lazy"></a><span class="loc"><a href="original.pdf#page=21" target="_blank" rel="noopener">PDF 第 21 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/22M76-220.png"><img src="assets/facsimile/22M76-220.png" alt="原文 · PDF 第 22 页" width="1421" height="504" loading="lazy"></a><span class="loc"><a href="original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/22W220-396.png"><img src="assets/facsimile/22W220-396.png" alt="图20 与原图注 · PDF 第 22 页" width="1819" height="568" loading="lazy"></a><span class="loc"><a href="original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/22W408-643.png"><img src="assets/facsimile/22W408-643.png" alt="表4 · PDF 第 22 页" width="1843" height="801" loading="lazy"></a><span class="loc"><a href="original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/22M650-796.png"><img src="assets/facsimile/22M650-796.png" alt="原文 · PDF 第 22 页" width="1421" height="511" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/23M76-179.png"><img src="assets/facsimile/23M76-179.png" alt="原文 · PDF 第 23 页" width="1421" height="361" loading="lazy"></a><span class="loc"><a href="original.pdf#page=22" target="_blank" rel="noopener">PDF 第 22 页 ↗</a> · <a href="original.pdf#page=23" target="_blank" rel="noopener">PDF 第 23 页 ↗</a></span>

<small>译注</small>

## 5. Conclusions

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/23M205-729.png"><img src="assets/facsimile/23M205-729.png" alt="原文 · PDF 第 23 页" width="1421" height="1835" loading="lazy"></a><span class="loc"><a href="original.pdf#page=23" target="_blank" rel="noopener">PDF 第 23 页 ↗</a></span>

<small>译注</small>

## Author Contributions and Declarations

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/23M735-795.png"><img src="assets/facsimile/23M735-795.png" alt="原文 · PDF 第 23 页" width="1421" height="211" loading="lazy"></a><span class="loc"><a href="original.pdf#page=23" target="_blank" rel="noopener">PDF 第 23 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/24M76-122.png"><img src="assets/facsimile/24M76-122.png" alt="原文 · PDF 第 24 页" width="1421" height="161" loading="lazy"></a><span class="loc"><a href="original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/24M125-171.png"><img src="assets/facsimile/24M125-171.png" alt="原文 · PDF 第 24 页" width="1421" height="162" loading="lazy"></a><span class="loc"><a href="original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/24M173-191.png"><img src="assets/facsimile/24M173-191.png" alt="原文 · PDF 第 24 页" width="1421" height="64" loading="lazy"></a><span class="loc"><a href="original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a></span>

## References

<a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/24W218-798.png"><img src="assets/facsimile/24W218-798.png" alt="参考文献1–25 · PDF 第 24 页" width="1843" height="1902" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/25W73-265.png"><img src="assets/facsimile/25W73-265.png" alt="参考文献1–25 · PDF 第 25 页" width="1841" height="624" loading="lazy"></a><span class="loc"><a href="original.pdf#page=24" target="_blank" rel="noopener">PDF 第 24 页 ↗</a> · <a href="original.pdf#page=25" target="_blank" rel="noopener">PDF 第 25 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/25W270-318.png"><img src="assets/facsimile/25W270-318.png" alt="原文 · PDF 第 25 页" width="1936" height="168" loading="lazy"></a><span class="loc"><a href="original.pdf#page=25" target="_blank" rel="noopener">PDF 第 25 页 ↗</a></span>
