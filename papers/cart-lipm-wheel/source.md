# Online Dynamic Motion Planning and Control for Wheeled Biped Robots

Songyan Xin, Sethu Vijayakumar · [原文](https://arxiv.org/abs/2003.03678v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · 中文翻译与分区影印，已调整排版。

## Abstract

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L188-346.png"><img src="assets/facsimile/1L188-346.png" alt="原文 · PDF 第 1 页" width="889" height="553" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L346-377.png"><img src="assets/facsimile/1L346-377.png" alt="原文 · PDF 第 1 页" width="889" height="109" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L706-736.png"><img src="assets/facsimile/1L706-736.png" alt="原文 · PDF 第 1 页" width="889" height="105" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

## I Introduction

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L420-608.png"><img src="assets/facsimile/1L420-608.png" alt="原文 · PDF 第 1 页" width="889" height="658" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/1R186-483.png"><img src="assets/facsimile/1R186-483.png" alt="图1 与原图注 · PDF 第 1 页" width="776" height="1028" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

### I-A Literature Review

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1L635-735.png"><img src="assets/facsimile/1L635-735.png" alt="原文 · PDF 第 1 页" width="889" height="351" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1R510-641.png"><img src="assets/facsimile/1R510-641.png" alt="原文 · PDF 第 1 页" width="889" height="459" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/1R641-735.png"><img src="assets/facsimile/1R641-735.png" alt="原文 · PDF 第 1 页" width="889" height="330" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L85-260.png"><img src="assets/facsimile/2L85-260.png" alt="原文 · PDF 第 2 页" width="889" height="613" loading="lazy"></a><span class="loc"><a href="original.pdf#page=1" target="_blank" rel="noopener">PDF 第 1 页 ↗</a> · <a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L260-376.png"><img src="assets/facsimile/2L260-376.png" alt="原文 · PDF 第 2 页" width="889" height="406" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L376-445.png"><img src="assets/facsimile/2L376-445.png" alt="原文 · PDF 第 2 页" width="889" height="242" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L445-644.png"><img src="assets/facsimile/2L445-644.png" alt="原文 · PDF 第 2 页" width="889" height="697" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

### I-B Contribution

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L664-711.png"><img src="assets/facsimile/2L664-711.png" alt="原文 · PDF 第 2 页" width="889" height="165" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2L711-736.png"><img src="assets/facsimile/2L711-736.png" alt="原文 · PDF 第 2 页" width="889" height="88" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R336-383.png"><img src="assets/facsimile/2R336-383.png" alt="原文 · PDF 第 2 页" width="889" height="165" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R383-442.png"><img src="assets/facsimile/2R383-442.png" alt="原文 · PDF 第 2 页" width="889" height="207" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

## II Control Framework

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/2R77-316.png"><img src="assets/facsimile/2R77-316.png" alt="图2 与原图注 · PDF 第 2 页" width="771" height="813" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/2R462-660.png"><img src="assets/facsimile/2R462-660.png" alt="原文 · PDF 第 2 页" width="889" height="693" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L85-121.png"><img src="assets/facsimile/3L85-121.png" alt="原文 · PDF 第 3 页" width="889" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a> · <a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/2R667-731.png"><img src="assets/facsimile/2R667-731.png" alt="图3 与原图注 · PDF 第 2 页" width="857" height="185" loading="lazy"></a><span class="loc"><a href="original.pdf#page=2" target="_blank" rel="noopener">PDF 第 2 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L121-215.png"><img src="assets/facsimile/3L121-215.png" alt="原文 · PDF 第 3 页" width="889" height="330" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

## III Motion Planner

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L235-295.png"><img src="assets/facsimile/3L235-295.png" alt="原文 · PDF 第 3 页" width="889" height="211" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-A Hybrid Model

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L315-432.png"><img src="assets/facsimile/3L315-432.png" alt="原文 · PDF 第 3 页" width="889" height="410" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L432-549.png"><img src="assets/facsimile/3L432-549.png" alt="原文 · PDF 第 3 页" width="889" height="410" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/3R77-221.png"><img src="assets/facsimile/3R77-221.png" alt="图4 与原图注 · PDF 第 3 页" width="815" height="485" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/3L552-594.png"><img style="width:min(100%,307px)" src="assets/facsimile/3L552-594.png" alt="式1–2 · PDF 第 3 页" width="559" height="113" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L595-657.png"><img src="assets/facsimile/3L595-657.png" alt="原文 · PDF 第 3 页" width="889" height="218" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

### III-B Rolling Motion Planning in the Sagittal Plane

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3L675-737.png"><img src="assets/facsimile/3L675-737.png" alt="原文 · PDF 第 3 页" width="889" height="218" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R241-303.png"><img src="assets/facsimile/3R241-303.png" alt="原文 · PDF 第 3 页" width="889" height="218" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/3R307-393.png"><img style="width:min(100%,406px)" src="assets/facsimile/3R307-393.png" alt="式3–4 · PDF 第 3 页" width="738" height="269" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R394-421.png"><img src="assets/facsimile/3R394-421.png" alt="原文 · PDF 第 3 页" width="889" height="95" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R421-467.png"><img src="assets/facsimile/3R421-467.png" alt="原文 · PDF 第 3 页" width="889" height="162" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/3R467-529.png"><img style="width:min(100%,345px)" src="assets/facsimile/3R467-529.png" alt="式5 · PDF 第 3 页" width="627" height="185" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R530-674.png"><img src="assets/facsimile/3R530-674.png" alt="原文 · PDF 第 3 页" width="889" height="504" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/3R675-696.png"><img style="width:min(100%,314px)" src="assets/facsimile/3R675-696.png" alt="式6 · PDF 第 3 页" width="570" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/3R698-737.png"><img src="assets/facsimile/3R698-737.png" alt="原文 · PDF 第 3 页" width="889" height="137" loading="lazy"></a><span class="loc"><a href="original.pdf#page=3" target="_blank" rel="noopener">PDF 第 3 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L85-169.png"><img src="assets/facsimile/4L85-169.png" alt="原文 · PDF 第 4 页" width="889" height="295" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### III-C Walking Motion Planning in the Frontal Plane

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L188-272.png"><img src="assets/facsimile/4L188-272.png" alt="原文 · PDF 第 4 页" width="889" height="294" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L274-365.png"><img style="width:min(100%,472px)" src="assets/facsimile/4L274-365.png" alt="式7–8 · PDF 第 4 页" width="859" height="303" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L366-413.png"><img src="assets/facsimile/4L366-413.png" alt="原文 · PDF 第 4 页" width="889" height="165" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L413-485.png"><img src="assets/facsimile/4L413-485.png" alt="原文 · PDF 第 4 页" width="889" height="253" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L487-505.png"><img style="width:min(100%,355px)" src="assets/facsimile/4L487-505.png" alt="式9 · PDF 第 4 页" width="645" height="45" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L506-567.png"><img src="assets/facsimile/4L506-567.png" alt="原文 · PDF 第 4 页" width="889" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L569-588.png"><img style="width:min(100%,354px)" src="assets/facsimile/4L569-588.png" alt="式10 · PDF 第 4 页" width="644" height="45" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L589-615.png"><img src="assets/facsimile/4L589-615.png" alt="原文 · PDF 第 4 页" width="889" height="92" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4L616-664.png"><img style="width:min(100%,372px)" src="assets/facsimile/4L616-664.png" alt="式11 · PDF 第 4 页" width="677" height="146" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4L665-737.png"><img src="assets/facsimile/4L665-737.png" alt="原文 · PDF 第 4 页" width="889" height="253" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R85-121.png"><img src="assets/facsimile/4R85-121.png" alt="原文 · PDF 第 4 页" width="889" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R122-158.png"><img style="width:min(100%,444px)" src="assets/facsimile/4R122-158.png" alt="式12 · PDF 第 4 页" width="808" height="108" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R159-335.png"><img src="assets/facsimile/4R159-335.png" alt="原文 · PDF 第 4 页" width="889" height="617" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

## IV Whole-body Controller

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R353-447.png"><img src="assets/facsimile/4R353-447.png" alt="原文 · PDF 第 4 页" width="889" height="330" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/4R447-466.png"><img style="width:min(100%,387px)" src="assets/facsimile/4R447-466.png" alt="式13 · PDF 第 4 页" width="703" height="50" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R466-588.png"><img src="assets/facsimile/4R466-588.png" alt="原文 · PDF 第 4 页" width="889" height="427" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a></span>

### IV-A Optimization Formulation

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/4R606-736.png"><img src="assets/facsimile/4R606-736.png" alt="原文 · PDF 第 4 页" width="889" height="455" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L82-107.png"><img src="assets/facsimile/5L82-107.png" alt="原文 · PDF 第 5 页" width="889" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=4" target="_blank" rel="noopener">PDF 第 4 页 ↗</a> · <a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5L107-135.png"><img style="width:min(100%,370px)" src="assets/facsimile/5L107-135.png" alt="式14 · PDF 第 5 页" width="673" height="88" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L135-185.png"><img src="assets/facsimile/5L135-185.png" alt="原文 · PDF 第 5 页" width="889" height="176" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

### IV-B Tasks

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L205-241.png"><img src="assets/facsimile/5L205-241.png" alt="原文 · PDF 第 5 页" width="889" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L241-277.png"><img src="assets/facsimile/5L241-277.png" alt="原文 · PDF 第 5 页" width="889" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5L277-317.png"><img style="width:min(100%,336px)" src="assets/facsimile/5L277-317.png" alt="式15a–15b · PDF 第 5 页" width="610" height="104" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L317-376.png"><img src="assets/facsimile/5L317-376.png" alt="原文 · PDF 第 5 页" width="889" height="207" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L376-458.png"><img src="assets/facsimile/5L376-458.png" alt="原文 · PDF 第 5 页" width="889" height="287" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L458-539.png"><img src="assets/facsimile/5L458-539.png" alt="原文 · PDF 第 5 页" width="889" height="284" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/5R81-366.png"><img src="assets/facsimile/5R81-366.png" alt="图5 与原图注 · PDF 第 5 页" width="862" height="987" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L539-587.png"><img src="assets/facsimile/5L539-587.png" alt="原文 · PDF 第 5 页" width="889" height="169" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5L588-609.png"><img style="width:min(100%,333px)" src="assets/facsimile/5L588-609.png" alt="式16 · PDF 第 5 页" width="605" height="37" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5L609-717.png"><img src="assets/facsimile/5L609-717.png" alt="原文 · PDF 第 5 页" width="889" height="379" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5L718-738.png"><img style="width:min(100%,326px)" src="assets/facsimile/5L718-738.png" alt="式17 · PDF 第 5 页" width="593" height="37" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R386-415.png"><img src="assets/facsimile/5R386-415.png" alt="原文 · PDF 第 5 页" width="889" height="102" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5R416-440.png"><img style="width:min(100%,432px)" src="assets/facsimile/5R416-440.png" alt="式18 · PDF 第 5 页" width="786" height="43" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R441-494.png"><img src="assets/facsimile/5R441-494.png" alt="原文 · PDF 第 5 页" width="889" height="186" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5R495-523.png"><img style="width:min(100%,458px)" src="assets/facsimile/5R495-523.png" alt="式19 · PDF 第 5 页" width="832" height="49" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R524-575.png"><img src="assets/facsimile/5R524-575.png" alt="原文 · PDF 第 5 页" width="889" height="179" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/5R575-606.png"><img style="width:min(100%,461px)" src="assets/facsimile/5R575-606.png" alt="式20 · PDF 第 5 页" width="839" height="86" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/5R606-737.png"><img src="assets/facsimile/5R606-737.png" alt="原文 · PDF 第 5 页" width="889" height="459" loading="lazy"></a><span class="loc"><a href="original.pdf#page=5" target="_blank" rel="noopener">PDF 第 5 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L392-463.png"><img src="assets/facsimile/6L392-463.png" alt="原文 · PDF 第 6 页" width="889" height="249" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/6L463-482.png"><img style="width:min(100%,405px)" src="assets/facsimile/6L463-482.png" alt="式21 · PDF 第 6 页" width="737" height="48" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L482-543.png"><img src="assets/facsimile/6L482-543.png" alt="原文 · PDF 第 6 页" width="889" height="214" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan equation" target="_blank" rel="noopener" href="assets/facsimile/6L543-563.png"><img style="width:min(100%,306px)" src="assets/facsimile/6L543-563.png" alt="式22 · PDF 第 6 页" width="557" height="47" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L563-600.png"><img src="assets/facsimile/6L563-600.png" alt="原文 · PDF 第 6 页" width="889" height="130" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

## V Simulation

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6L615-736.png"><img src="assets/facsimile/6L615-736.png" alt="原文 · PDF 第 6 页" width="889" height="424" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

### V-A Rolling

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6R409-515.png"><img src="assets/facsimile/6R409-515.png" alt="原文 · PDF 第 6 页" width="889" height="372" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/6W78-371.png"><img src="assets/facsimile/6W78-371.png" alt="图6 与原图注 · PDF 第 6 页" width="1693" height="1000" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/6R515-586.png"><img src="assets/facsimile/6R515-586.png" alt="原文 · PDF 第 6 页" width="889" height="249" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7L395-431.png"><img src="assets/facsimile/7L395-431.png" alt="原文 · PDF 第 7 页" width="889" height="127" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a> · <a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/6R588-731.png"><img src="assets/facsimile/6R588-731.png" alt="图7 与原图注 · PDF 第 6 页" width="860" height="439" loading="lazy"></a><span class="loc"><a href="original.pdf#page=6" target="_blank" rel="noopener">PDF 第 6 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7L431-503.png"><img src="assets/facsimile/7L431-503.png" alt="原文 · PDF 第 7 页" width="889" height="253" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### V-B Walking

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7L617-736.png"><img src="assets/facsimile/7L617-736.png" alt="原文 · PDF 第 7 页" width="889" height="417" loading="lazy"></a><a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R394-445.png"><img src="assets/facsimile/7R394-445.png" alt="原文 · PDF 第 7 页" width="889" height="179" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7L521-607.png"><img src="assets/facsimile/7L521-607.png" alt="图10 与原图注 · PDF 第 7 页" width="819" height="248" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

### V-C Hybrid Locomotion

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R475-571.png"><img src="assets/facsimile/7R475-571.png" alt="原文 · PDF 第 7 页" width="889" height="337" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R571-687.png"><img src="assets/facsimile/7R571-687.png" alt="原文 · PDF 第 7 页" width="889" height="407" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7W79-229.png"><img src="assets/facsimile/7W79-229.png" alt="图8 与原图注 · PDF 第 7 页" width="1752" height="503" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/7R687-736.png"><img src="assets/facsimile/7R687-736.png" alt="原文 · PDF 第 7 页" width="889" height="172" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan sourcefigure" target="_blank" rel="noopener" href="assets/facsimile/7W230-375.png"><img src="assets/facsimile/7W230-375.png" alt="图9 与原图注 · PDF 第 7 页" width="1752" height="468" loading="lazy"></a><span class="loc"><a href="original.pdf#page=7" target="_blank" rel="noopener">PDF 第 7 页 ↗</a></span>

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8L84-169.png"><img src="assets/facsimile/8L84-169.png" alt="原文 · PDF 第 8 页" width="889" height="298" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## VI Conclusion and Future Works

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8L191-449.png"><img src="assets/facsimile/8L191-449.png" alt="原文 · PDF 第 8 页" width="889" height="904" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## Acknowledgments

<a class="scan text" target="_blank" rel="noopener" href="assets/facsimile/8L470-543.png"><img src="assets/facsimile/8L470-543.png" alt="原文 · PDF 第 8 页" width="889" height="256" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>

## References

<a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/8L562-737.png"><img src="assets/facsimile/8L562-737.png" alt="参考文献1–27 · PDF 第 8 页" width="846" height="582" loading="lazy"></a><a class="scan references" target="_blank" rel="noopener" href="assets/facsimile/8R83-737.png"><img src="assets/facsimile/8R83-737.png" alt="参考文献1–27 · PDF 第 8 页" width="860" height="2249" loading="lazy"></a><span class="loc"><a href="original.pdf#page=8" target="_blank" rel="noopener">PDF 第 8 页 ↗</a></span>
