// Build dependency: npm install --no-save mathjax-full@3.2.2
const { readFileSync } = require('node:fs');
const { mathjax } = require('mathjax-full/js/mathjax.js');
const { TeX } = require('mathjax-full/js/input/tex.js');
const { SVG } = require('mathjax-full/js/output/svg.js');
const { liteAdaptor } = require('mathjax-full/js/adaptors/liteAdaptor.js');
const { RegisterHTMLHandler } = require('mathjax-full/js/handlers/html.js');
const { AllPackages } = require('mathjax-full/js/input/tex/AllPackages.js');

const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const output = new SVG({ fontCache: 'global' });
const document = mathjax.document('', {
    InputJax: new TeX({ packages: AllPackages }),
    OutputJax: output,
});

const formulas = JSON.parse(readFileSync(0, 'utf8'));
const rendered = formulas.map(({ tex, display }) => {
    const container = document.convert(tex, { display });
    const markup = adaptor.outerHTML(container);
    const error = markup.match(/data-mjx-error="([^"]+)"/);
    if (error) {
        throw new Error('MathJax could not render ' + tex + ': ' + error[1]);
    }
    return adaptor.outerHTML(adaptor.firstChild(container));
});
const glyphs = adaptor.outerHTML(output.fontCache.getCache());
process.stdout.write(JSON.stringify({ rendered, glyphs }));
