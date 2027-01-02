const katex = require('katex');
const fs = require('fs');
const inp = JSON.parse(fs.readFileSync('math_in.json', 'utf8'));
const out = inp.map(m => {
  try {
    return katex.renderToString(m.tex, { displayMode: m.display, throwOnError: true, output: 'html', strict: false });
  } catch (e) {
    console.error('KaTeX 오류:', m.tex, e.message);
    process.exitCode = 1;
    return '<span style="color:red">' + m.tex + '</span>';
  }
});
fs.writeFileSync('math_out.json', JSON.stringify(out));
