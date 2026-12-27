# C3-LoRM: Unified Multi-Skill Locomotion Control for Wheel-Legged Robots via Contrastive Command-Conditioned Low-Rank Modulation

Xing He, Jiatao Ding, Liang Hu · [原文](https://arxiv.org/abs/2612.11178v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

## Abstract

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L199-562.png"><img src="assets/facsimile/1L199-562.png" alt="原文 · PDF 第 1 页" width="911" height="1271" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L705-751.png"><img src="assets/facsimile/1L705-751.png" alt="原文 · PDF 第 1 页" width="911" height="162" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## I Introduction

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L593-704.png"><img src="assets/facsimile/1L593-704.png" alt="原文 · PDF 第 1 页" width="911" height="389" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1R197-333.png"><img src="assets/facsimile/1R197-333.png" alt="原文 · PDF 第 1 页" width="917" height="477" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/1R337-599.png"><img src="assets/facsimile/1R337-599.png" alt="图1 与原图注 · PDF 第 1 页" width="888" height="909" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1R602-750.png"><img src="assets/facsimile/1R602-750.png" alt="原文 · PDF 第 1 页" width="917" height="518" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L54-404.png"><img src="assets/facsimile/2L54-404.png" alt="原文 · PDF 第 2 页" width="911" height="1225" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a> · <a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L404-464.png"><img src="assets/facsimile/2L404-464.png" alt="原文 · PDF 第 2 页" width="911" height="210" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L464-524.png"><img src="assets/facsimile/2L464-524.png" alt="原文 · PDF 第 2 页" width="911" height="210" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L524-572.png"><img src="assets/facsimile/2L524-572.png" alt="原文 · PDF 第 2 页" width="911" height="168" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L572-634.png"><img src="assets/facsimile/2L572-634.png" alt="原文 · PDF 第 2 页" width="911" height="217" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

## II Related Work

### II-A Learning-based Legged and Wheel-Legged Locomotion

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L673-751.png"><img src="assets/facsimile/2L673-751.png" alt="原文 · PDF 第 2 页" width="911" height="274" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R54-333.png"><img src="assets/facsimile/2R54-333.png" alt="原文 · PDF 第 2 页" width="917" height="977" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### II-B Multi-Task Learning for Locomotion Control

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R360-750.png"><img src="assets/facsimile/2R360-750.png" alt="原文 · PDF 第 2 页" width="917" height="1365" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L387-463.png"><img src="assets/facsimile/3L387-463.png" alt="原文 · PDF 第 3 页" width="911" height="267" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a> · <a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

## III System Overview &amp; Problem Formulation

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L500-623.png"><img src="assets/facsimile/3L500-623.png" alt="原文 · PDF 第 3 页" width="911" height="431" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-A System Framework

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/3W53-375.png"><img src="assets/facsimile/3W53-375.png" alt="图2 与原图注 · PDF 第 3 页" width="1809" height="1111" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L650-751.png"><img src="assets/facsimile/3L650-751.png" alt="原文 · PDF 第 3 页" width="911" height="354" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R386-740.png"><img src="assets/facsimile/3R386-740.png" alt="原文 · PDF 第 3 页" width="917" height="1239" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-B Command-Conditioned RL Formulation

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L69-588.png"><img src="assets/facsimile/4L69-588.png" alt="原文 · PDF 第 4 页" width="911" height="1817" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L588-620.png"><img style="width:min(100%,397px)" src="assets/facsimile/4L588-620.png" alt="式1 · PDF 第 4 页" width="721" height="95" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L620-681.png"><img src="assets/facsimile/4L620-681.png" alt="原文 · PDF 第 4 页" width="911" height="212" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<small>译注</small>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L681-715.png"><img style="width:min(100%,349px)" src="assets/facsimile/4L681-715.png" alt="式2 · PDF 第 4 页" width="634" height="112" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L715-743.png"><img src="assets/facsimile/4L715-743.png" alt="原文 · PDF 第 4 页" width="911" height="99" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R54-142.png"><img src="assets/facsimile/4R54-142.png" alt="原文 · PDF 第 4 页" width="917" height="308" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### III-C Training Objective

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R168-204.png"><img src="assets/facsimile/4R168-204.png" alt="原文 · PDF 第 4 页" width="917" height="126" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R204-222.png"><img style="width:min(100%,371px)" src="assets/facsimile/4R204-222.png" alt="式3 · PDF 第 4 页" width="675" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R222-333.png"><img src="assets/facsimile/4R222-333.png" alt="原文 · PDF 第 4 页" width="917" height="389" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R333-355.png"><img style="width:min(100%,377px)" src="assets/facsimile/4R333-355.png" alt="式4 · PDF 第 4 页" width="685" height="55" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R355-442.png"><img src="assets/facsimile/4R355-442.png" alt="原文 · PDF 第 4 页" width="917" height="305" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R442-463.png"><img style="width:min(100%,338px)" src="assets/facsimile/4R442-463.png" alt="式5 · PDF 第 4 页" width="614" height="40" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R463-575.png"><img src="assets/facsimile/4R463-575.png" alt="原文 · PDF 第 4 页" width="917" height="393" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

## IV The C³-LoRM Methodology

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R597-674.png"><img src="assets/facsimile/4R597-674.png" alt="原文 · PDF 第 4 页" width="917" height="270" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### IV-A C²-LoRM Architecture

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R699-751.png"><img src="assets/facsimile/4R699-751.png" alt="原文 · PDF 第 4 页" width="917" height="183" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L284-505.png"><img src="assets/facsimile/5L284-505.png" alt="原文 · PDF 第 5 页" width="911" height="774" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a> · <a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5L505-526.png"><img style="width:min(100%,387px)" src="assets/facsimile/5L505-526.png" alt="式6 · PDF 第 5 页" width="703" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L526-675.png"><img src="assets/facsimile/5L526-675.png" alt="原文 · PDF 第 5 页" width="911" height="522" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/5L53-273.png"><img src="assets/facsimile/5L53-273.png" alt="图3 与原图注 · PDF 第 5 页" width="889" height="757" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### IV-B Contrastive Modulation Regularization

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L699-751.png"><img src="assets/facsimile/5L699-751.png" alt="原文 · PDF 第 5 页" width="911" height="183" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R259-385.png"><img src="assets/facsimile/5R259-385.png" alt="原文 · PDF 第 5 页" width="917" height="442" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5R385-403.png"><img style="width:min(100%,322px)" src="assets/facsimile/5R385-403.png" alt="式7 · PDF 第 5 页" width="585" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R403-464.png"><img src="assets/facsimile/5R403-464.png" alt="原文 · PDF 第 5 页" width="917" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5R464-499.png"><img style="width:min(100%,351px)" src="assets/facsimile/5R464-499.png" alt="式8 · PDF 第 5 页" width="639" height="110" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R499-526.png"><img src="assets/facsimile/5R499-526.png" alt="原文 · PDF 第 5 页" width="917" height="95" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5R526-557.png"><img style="width:min(100%,380px)" src="assets/facsimile/5R526-557.png" alt="式9 · PDF 第 5 页" width="690" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R557-668.png"><img src="assets/facsimile/5R557-668.png" alt="原文 · PDF 第 5 页" width="917" height="389" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/5R53-247.png"><img src="assets/facsimile/5R53-247.png" alt="图4 与原图注 · PDF 第 5 页" width="889" height="670" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

## V Experiment Results

### V-A Experimental Setup

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R707-750.png"><img src="assets/facsimile/5R707-750.png" alt="原文 · PDF 第 5 页" width="917" height="151" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L54-274.png"><img src="assets/facsimile/6L54-274.png" alt="原文 · PDF 第 6 页" width="911" height="770" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a> · <a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/6L278-477.png"><img src="assets/facsimile/6L278-477.png" alt="表1 · PDF 第 6 页" width="718" height="682" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L480-620.png"><img src="assets/facsimile/6L480-620.png" alt="原文 · PDF 第 6 页" width="911" height="490" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

### V-B Multitask Performance

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L645-746.png"><img src="assets/facsimile/6L645-746.png" alt="原文 · PDF 第 6 页" width="911" height="354" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6R54-739.png"><img src="assets/facsimile/6R54-739.png" alt="原文 · PDF 第 6 页" width="917" height="2398" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/7W54-271.png"><img src="assets/facsimile/7W54-271.png" alt="表2 · PDF 第 7 页" width="1810" height="732" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7L278-501.png"><img src="assets/facsimile/7L278-501.png" alt="图5 与原图注 · PDF 第 7 页" width="888" height="745" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7L510-742.png"><img src="assets/facsimile/7L510-742.png" alt="图6 与原图注 · PDF 第 7 页" width="888" height="758" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/7R280-362.png"><img src="assets/facsimile/7R280-362.png" alt="表3 · PDF 第 7 页" width="884" height="263" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R369-749.png"><img src="assets/facsimile/7R369-749.png" alt="原文 · PDF 第 7 页" width="917" height="1331" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8L691-748.png"><img src="assets/facsimile/8L691-748.png" alt="原文 · PDF 第 8 页" width="911" height="200" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8R486-516.png"><img src="assets/facsimile/8R486-516.png" alt="原文 · PDF 第 8 页" width="917" height="105" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a> · <a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/8W52-359.png"><img src="assets/facsimile/8W52-359.png" alt="图7 与原图注 · PDF 第 8 页" width="1593" height="1065" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/8L365-559.png"><img src="assets/facsimile/8L365-559.png" alt="图8 与原图注 · PDF 第 8 页" width="825" height="651" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/8L565-682.png"><img src="assets/facsimile/8L565-682.png" alt="表4 · PDF 第 8 页" width="880" height="388" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/9W53-328.png"><img src="assets/facsimile/9W53-328.png" alt="图9 与原图注 · PDF 第 9 页" width="1591" height="931" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### V-C Training Performance

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8R542-749.png"><img src="assets/facsimile/8R542-749.png" alt="原文 · PDF 第 8 页" width="917" height="725" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/8R372-477.png"><img src="assets/facsimile/8R372-477.png" alt="表5 · PDF 第 8 页" width="896" height="347" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/9L335-609.png"><img src="assets/facsimile/9L335-609.png" alt="图10 与原图注 · PDF 第 9 页" width="888" height="936" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### V-D Capacity and Objective Ablations

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/9L635-751.png"><img src="assets/facsimile/9L635-751.png" alt="原文 · PDF 第 9 页" width="911" height="407" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/9R554-739.png"><img src="assets/facsimile/9R554-739.png" alt="原文 · PDF 第 9 页" width="917" height="648" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/9R338-454.png"><img src="assets/facsimile/9R338-454.png" alt="表6 · PDF 第 9 页" width="890" height="378" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/9R456-545.png"><img src="assets/facsimile/9R456-545.png" alt="表7 · PDF 第 9 页" width="880" height="287" loading="lazy"></a><span class="loc"><a href="original.pdf#page=9" target="_blank" rel="noopener">PDF 第 9 页 ↗</a></span>

### V-E Latent Space Analysis

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10L213-265.png"><img src="assets/facsimile/10L213-265.png" alt="原文 · PDF 第 10 页" width="911" height="183" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10L360-674.png"><img src="assets/facsimile/10L360-674.png" alt="原文 · PDF 第 10 页" width="911" height="1099" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/10L53-186.png"><img src="assets/facsimile/10L53-186.png" alt="图11 与原图注 · PDF 第 10 页" width="888" height="452" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan table" target="_blank" rel="noopener" href="assets/facsimile/10L270-356.png"><img src="assets/facsimile/10L270-356.png" alt="表8 · PDF 第 10 页" width="850" height="287" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

### V-F Latent Interpolation and Unseen Command Combinations

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10L700-751.png"><img src="assets/facsimile/10L700-751.png" alt="原文 · PDF 第 10 页" width="911" height="179" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10R54-298.png"><img src="assets/facsimile/10R54-298.png" alt="原文 · PDF 第 10 页" width="917" height="854" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/10R298-330.png"><img style="width:min(100%,366px)" src="assets/facsimile/10R298-330.png" alt="式10 · PDF 第 10 页" width="665" height="96" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10R330-681.png"><img src="assets/facsimile/10R330-681.png" alt="原文 · PDF 第 10 页" width="917" height="1229" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/11W53-408.png"><img src="assets/facsimile/11W53-408.png" alt="图12 与原图注 · PDF 第 11 页" width="1809" height="1215" loading="lazy"></a><span class="loc"><a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/11L415-537.png"><img src="assets/facsimile/11L415-537.png" alt="图13 与原图注 · PDF 第 11 页" width="888" height="394" loading="lazy"></a><span class="loc"><a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

## VI Conclusion

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/10R704-748.png"><img src="assets/facsimile/10R704-748.png" alt="原文 · PDF 第 10 页" width="917" height="154" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/11L548-748.png"><img src="assets/facsimile/11L548-748.png" alt="原文 · PDF 第 11 页" width="911" height="700" loading="lazy"></a><span class="loc"><a href="original.pdf#page=10" target="_blank" rel="noopener">PDF 第 10 页 ↗</a> · <a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a></span>

## References

<a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/11R437-751.png"><img src="assets/facsimile/11R437-751.png" alt="参考文献1–53 · PDF 第 11 页" width="874" height="1038" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/12L53-751.png"><img src="assets/facsimile/12L53-751.png" alt="参考文献1–53 · PDF 第 12 页" width="891" height="2413" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/12R53-751.png"><img src="assets/facsimile/12R53-751.png" alt="参考文献1–53 · PDF 第 12 页" width="888" height="2418" loading="lazy"></a><span class="loc"><a href="original.pdf#page=11" target="_blank" rel="noopener">PDF 第 11 页 ↗</a> · <a href="original.pdf#page=12" target="_blank" rel="noopener">PDF 第 12 页 ↗</a></span>
