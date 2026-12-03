# 译读核查

- 来源为用户提供的 arXiv:2211.11076v1 PDF，共 6 页。仓库收录原 PDF、逐页抽取文本、可编辑译文及对照数据。
- 正文涵盖摘要至结论、算法 1 和 3 幅图，参考文献保留英文。与源 PDF 核对图体裁剪与公式转录，式（5）、（11）、（12b）、（14）的原文记号或排印差异已在对应段落中标出。
- article_translator 项目校验通过。Chrome 在 390 像素宽度下检查了中文与中英对照模式。中文有 16 个独立显示公式块，对照有 32 个，MathJax 错误为 0，3 幅图均已加载，页面无整体横向溢出。
- 对照的英文来自 PDF 文本层。跨栏段落和算法做了重排，编号公式采用同一份 LaTeX 转录。精确排印可随时对照原 PDF。
# 公式显示修复（2026-12-03）

- 在构建时用 MathJax 3.2.2 将 LaTeX 排为 SVG，公式和共享字形随 HTML 发布。原始 LaTeX 保留在译文 Markdown 与对照数据中。
- Chrome 在阻断 JavaScript 资源时，于 390 和 1280 像素宽度核对中文页的 16 组独立公式及 145 处行内公式、中英对照页的 32 组独立公式。公式字形引用均有效，阅读模式切换无错误，页面无整体横向溢出。
- 重建需要 Python Markdown、Node.js 和 `mathjax-full@3.2.2`。以 `npm install --no-save mathjax-full@3.2.2` 安装构建依赖后，运行 `python papers/flexible-object-handling-ilc/build_reader.py`。阅读页无需运行 MathJax 脚本。
