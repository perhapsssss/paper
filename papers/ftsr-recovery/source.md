# Robust Fall Recovery for Armless Bipedal-Wheeled Robots Via Force-Guided Learning

Haidong Hou, Zhangguo Yu, Tao Han, Hengbo Qi, Khaleel Ghazal, Yu Zhang, Yidong Du, Xuechao Chen, Fei Meng · [原文](https://arxiv.org/abs/2606.14270v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

## Abstract

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L175-468.png"><img src="assets/facsimile/1L175-468.png" alt="原文 · PDF 第 1 页" width="911" height="1026" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L469-493.png"><img src="assets/facsimile/1L469-493.png" alt="原文 · PDF 第 1 页" width="911" height="85" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L647-751.png"><img src="assets/facsimile/1L647-751.png" alt="原文 · PDF 第 1 页" width="911" height="365" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## I Introduction

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L518-644.png"><img src="assets/facsimile/1L518-644.png" alt="原文 · PDF 第 1 页" width="911" height="441" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1R398-751.png"><img src="assets/facsimile/1R398-751.png" alt="原文 · PDF 第 1 页" width="917" height="1236" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L54-497.png"><img src="assets/facsimile/2L54-497.png" alt="原文 · PDF 第 2 页" width="911" height="1551" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/1R172-376.png"><img src="assets/facsimile/1R172-376.png" alt="图1 与原图注 · PDF 第 1 页" width="888" height="704" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L498-570.png"><img src="assets/facsimile/2L498-570.png" alt="原文 · PDF 第 2 页" width="911" height="252" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L570-606.png"><img src="assets/facsimile/2L570-606.png" alt="原文 · PDF 第 2 页" width="911" height="126" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L606-656.png"><img src="assets/facsimile/2L606-656.png" alt="原文 · PDF 第 2 页" width="911" height="175" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

## II Method

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L677-751.png"><img src="assets/facsimile/2L677-751.png" alt="原文 · PDF 第 2 页" width="911" height="260" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R54-130.png"><img src="assets/facsimile/2R54-130.png" alt="原文 · PDF 第 2 页" width="917" height="266" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### II-A Constrained Markov Decision Process

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R162-381.png"><img src="assets/facsimile/2R162-381.png" alt="原文 · PDF 第 2 页" width="917" height="767" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/2R381-439.png"><img style="width:min(100%,385px)" src="assets/facsimile/2R381-439.png" alt="式1 · PDF 第 2 页" width="700" height="163" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R439-478.png"><img src="assets/facsimile/2R439-478.png" alt="原文 · PDF 第 2 页" width="917" height="137" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/2R478-525.png"><img style="width:min(100%,395px)" src="assets/facsimile/2R478-525.png" alt="式2 · PDF 第 2 页" width="719" height="114" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R525-575.png"><img src="assets/facsimile/2R525-575.png" alt="原文 · PDF 第 2 页" width="917" height="176" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/2R575-664.png"><img style="width:min(100%,435px)" src="assets/facsimile/2R575-664.png" alt="式3 · PDF 第 2 页" width="791" height="235" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R664-753.png"><img src="assets/facsimile/2R664-753.png" alt="原文 · PDF 第 2 页" width="917" height="312" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### II-B Force-Guided Reinforcement Learning Framework

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/3W53-262.png"><img src="assets/facsimile/3W53-262.png" alt="图2 与原图注 · PDF 第 3 页" width="1810" height="711" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L298-614.png"><img src="assets/facsimile/3L298-614.png" alt="原文 · PDF 第 3 页" width="911" height="1106" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/3R279-383.png"><img src="assets/facsimile/3R279-383.png" alt="表1 · PDF 第 3 页" width="794" height="325" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### II-C Force-Guided Fall Recovery Training

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L652-751.png"><img src="assets/facsimile/3L652-751.png" alt="原文 · PDF 第 3 页" width="911" height="347" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/3R385-460.png"><img style="width:min(100%,412px)" src="assets/facsimile/3R385-460.png" alt="式4 · PDF 第 3 页" width="749" height="187" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R460-751.png"><img src="assets/facsimile/3R460-751.png" alt="原文 · PDF 第 3 页" width="917" height="1019" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L54-106.png"><img src="assets/facsimile/4L54-106.png" alt="原文 · PDF 第 4 页" width="911" height="182" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a> · <a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L106-196.png"><img style="width:min(100%,475px)" src="assets/facsimile/4L106-196.png" alt="式5 · PDF 第 4 页" width="863" height="273" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L196-319.png"><img src="assets/facsimile/4L196-319.png" alt="原文 · PDF 第 4 页" width="911" height="431" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L319-379.png"><img style="width:min(100%,424px)" src="assets/facsimile/4L319-379.png" alt="式6 · PDF 第 4 页" width="771" height="190" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L379-540.png"><img src="assets/facsimile/4L379-540.png" alt="原文 · PDF 第 4 页" width="911" height="564" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L540-684.png"><img style="width:min(100%,432px)" src="assets/facsimile/4L540-684.png" alt="式7–8 · PDF 第 4 页" width="786" height="471" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L684-753.png"><img src="assets/facsimile/4L684-753.png" alt="原文 · PDF 第 4 页" width="911" height="242" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R54-141.png"><img src="assets/facsimile/4R54-141.png" alt="原文 · PDF 第 4 页" width="917" height="305" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R141-184.png"><img style="width:min(100%,399px)" src="assets/facsimile/4R141-184.png" alt="式9 · PDF 第 4 页" width="725" height="112" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R184-248.png"><img src="assets/facsimile/4R184-248.png" alt="原文 · PDF 第 4 页" width="917" height="224" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R248-297.png"><img style="width:min(100%,464px)" src="assets/facsimile/4R248-297.png" alt="式10 · PDF 第 4 页" width="844" height="112" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/4R298-578.png"><img src="assets/facsimile/4R298-578.png" alt="算法1 · PDF 第 4 页" width="890" height="900" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### II-D Height-progressive Stage-wise Rewards

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R604-753.png"><img src="assets/facsimile/4R604-753.png" alt="原文 · PDF 第 4 页" width="917" height="522" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L270-478.png"><img src="assets/facsimile/5L270-478.png" alt="原文 · PDF 第 5 页" width="911" height="728" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a> · <a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/5L54-268.png"><img src="assets/facsimile/5L54-268.png" alt="表2 · PDF 第 5 页" width="889" height="724" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L478-527.png"><img src="assets/facsimile/5L478-527.png" alt="原文 · PDF 第 5 页" width="911" height="172" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L527-610.png"><img src="assets/facsimile/5L527-610.png" alt="原文 · PDF 第 5 页" width="911" height="291" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L610-648.png"><img src="assets/facsimile/5L610-648.png" alt="原文 · PDF 第 5 页" width="911" height="133" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

## III Experiments and Results

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L676-751.png"><img src="assets/facsimile/5L676-751.png" alt="原文 · PDF 第 5 页" width="911" height="263" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### III-A Training Details

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R419-699.png"><img src="assets/facsimile/5R419-699.png" alt="原文 · PDF 第 5 页" width="917" height="981" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/5R54-206.png"><img src="assets/facsimile/5R54-206.png" alt="表3 · PDF 第 5 页" width="810" height="515" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### III-B Simulation Results

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R724-752.png"><img src="assets/facsimile/5R724-752.png" alt="原文 · PDF 第 5 页" width="917" height="98" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L403-418.png"><img src="assets/facsimile/6L403-418.png" alt="原文 · PDF 第 6 页" width="911" height="53" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a> · <a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L420-458.png"><img src="assets/facsimile/6L420-458.png" alt="原文 · PDF 第 6 页" width="911" height="133" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L458-494.png"><img src="assets/facsimile/6L458-494.png" alt="原文 · PDF 第 6 页" width="911" height="126" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L494-541.png"><img src="assets/facsimile/6L494-541.png" alt="原文 · PDF 第 6 页" width="911" height="165" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L541-589.png"><img src="assets/facsimile/6L541-589.png" alt="原文 · PDF 第 6 页" width="911" height="169" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L589-625.png"><img src="assets/facsimile/6L589-625.png" alt="原文 · PDF 第 6 页" width="911" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L625-649.png"><img src="assets/facsimile/6L625-649.png" alt="原文 · PDF 第 6 页" width="911" height="85" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L649-685.png"><img src="assets/facsimile/6L649-685.png" alt="原文 · PDF 第 6 页" width="911" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L685-699.png"><img src="assets/facsimile/6L685-699.png" alt="原文 · PDF 第 6 页" width="911" height="50" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/6W54-228.png"><img src="assets/facsimile/6W54-228.png" alt="表4 · PDF 第 6 页" width="1787" height="589" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L699-752.png"><img src="assets/facsimile/6L699-752.png" alt="原文 · PDF 第 6 页" width="911" height="186" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6R675-752.png"><img src="assets/facsimile/6R675-752.png" alt="原文 · PDF 第 6 页" width="917" height="270" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7L430-751.png"><img src="assets/facsimile/7L430-751.png" alt="原文 · PDF 第 7 页" width="911" height="1124" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R430-471.png"><img src="assets/facsimile/7R430-471.png" alt="原文 · PDF 第 7 页" width="917" height="144" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a> · <a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/5R208-385.png"><img src="assets/facsimile/5R208-385.png" alt="图3 与原图注 · PDF 第 5 页" width="889" height="588" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/6W232-385.png"><img src="assets/facsimile/6W232-385.png" alt="图4 与原图注 · PDF 第 6 页" width="1809" height="493" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/6R400-655.png"><img src="assets/facsimile/6R400-655.png" alt="图5 与原图注 · PDF 第 6 页" width="888" height="875" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

### III-C Real-World Experiments

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R496-752.png"><img src="assets/facsimile/7R496-752.png" alt="原文 · PDF 第 7 页" width="917" height="896" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7W53-276.png"><img src="assets/facsimile/7W53-276.png" alt="图6 与原图注 · PDF 第 7 页" width="1810" height="774" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7W281-411.png"><img src="assets/facsimile/7W281-411.png" alt="图7 与原图注 · PDF 第 7 页" width="1810" height="434" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/8L221-286.png"><img src="assets/facsimile/8L221-286.png" alt="表5 · PDF 第 8 页" width="824" height="198" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<small>译注</small>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/8W53-205.png"><img src="assets/facsimile/8W53-205.png" alt="图8 与原图注 · PDF 第 8 页" width="1810" height="519" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## IV Conclusion

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8L314-486.png"><img src="assets/facsimile/8L314-486.png" alt="原文 · PDF 第 8 页" width="911" height="602" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## Acknowledgments

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8L508-536.png"><img src="assets/facsimile/8L508-536.png" alt="原文 · PDF 第 8 页" width="911" height="98" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## References

<a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/8L558-752.png"><img src="assets/facsimile/8L558-752.png" alt="参考文献1–27 · PDF 第 8 页" width="873" height="659" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/8R220-752.png"><img src="assets/facsimile/8R220-752.png" alt="参考文献1–27 · PDF 第 8 页" width="888" height="1831" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>
