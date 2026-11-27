// Builds ../README.html from ../README.md with the SVG figures embedded.
// Needs marked:  npm i marked   then   node build_readme_html.cjs
const fs = require('fs'), path = require('path');
const { marked } = require('marked');
const root = path.join(__dirname, '..');
let md = fs.readFileSync(path.join(root, 'README.md'), 'utf8');
md = md.replace(/^(<p align="center">.*<\/p>\n\n)+/, '');  // badges, links and hero image
let body = marked.parse(md);
const svg = n => 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(__dirname, 'figures', n + '.svg')).toString('base64');
body = body.replace(/<p align="center"><img src="docs\/figures\/([\w-]+)\.png" alt="([^"]*)"[^>]*><\/p>/g,
  (_, n, alt) => `<figure tabindex="0" aria-label="${alt}"><img src="${svg(n)}" alt="${alt}"></figure>`);
body = body.replace(/<blockquote>\s*<p>\[!WARNING\]\s*/, '<blockquote class="warn"><p><strong>Warning.</strong> ');
const nav = [];
body = body.replace(/<h2>(.*?)<\/h2>/g, (_, t) => {
  const id = t.replace(/&#39;|'/g, '').toLowerCase().replace(/[^a-z]+/g, '-');
  nav.push(`<a href="#${id}">${t}</a>`);
  return `<h2 id="${id}">${t}</h2>`;
});
body = body.replace(/<table>[\s\S]*?<\/table>/g, t => `<div class="scroll">${t}</div>`);
const alt = 'You say: I want to test my soft gripper. The skill asks what you want to know and what you expect. A camera, a gripper and a force sensor are recorded after one start signal.';
fs.writeFileSync(path.join(root, 'README.html'), `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Robotics experiment</title>
<style>
:root{--bg:#F8F6F1;--surface:#FFFFFF;--soft:#ECE8DE;--fg:#1E2328;--muted:#59616A;--line:#CFCABF;--accent:#C8321F;
--text:"Segoe UI","Helvetica Neue",Helvetica,Arial,sans-serif;--mono:Consolas,"SF Mono",Menlo,monospace}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:24px}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 var(--text)}
.hero{max-width:1240px;margin:0 auto;padding:16px 24px 0}.hero img{display:block;width:100%;height:auto}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.page{max-width:1240px;margin:0 auto;padding:24px 24px 96px;display:grid;grid-template-columns:190px minmax(0,1fr);gap:56px}
nav{position:sticky;top:24px;align-self:start;border-top:3px solid var(--fg);padding-top:12px}
nav a{display:block;padding:5px 0;color:var(--muted);text-decoration:none;font-size:15px;line-height:1.4}
nav a:hover{color:var(--fg);text-decoration:underline;text-underline-offset:3px}
main>*{max-width:70ch}main>figure,main>.scroll{max-width:none}
h2{font-size:28px;line-height:1.2;letter-spacing:-.01em;margin:72px 0 14px;text-wrap:balance}
main>p:first-child{font-size:21px;line-height:1.5;margin-top:0}
p{margin:0 0 16px}ul,ol{padding-left:22px;margin:0 0 18px}li{margin:6px 0}
a{color:var(--fg);text-underline-offset:3px;text-decoration-thickness:1px}a:hover{text-decoration-thickness:2px}
a:focus-visible,figure:focus-visible{outline:3px solid var(--fg);outline-offset:3px}
figure{margin:24px 0 28px;border:1px solid var(--line);overflow-x:auto}figure img{display:block;width:100%;min-width:660px;height:auto}
code{font-family:var(--mono);font-size:.9em;background:var(--soft);padding:1px 5px;border-radius:3px}
pre{background:var(--fg);color:#F3F1EC;padding:18px 20px;overflow-x:auto;border-radius:4px;line-height:1.55}pre code{background:none;padding:0;color:inherit}
blockquote{margin:20px 0;padding:14px 20px;background:var(--surface);border:1px solid var(--line);font-size:18px}blockquote p{margin:0}
blockquote.warn{border:2px solid var(--fg)}
.scroll{overflow-x:auto;margin:18px 0}table{border-collapse:collapse;width:100%;min-width:480px;font-size:16px}
th,td{text-align:left;padding:10px 14px 10px 0;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--muted);font-weight:600;border-bottom:2px solid var(--fg)}
@media(max-width:860px){.page{display:block;padding-top:16px}nav{position:static;margin-bottom:32px;columns:2}nav a{padding:8px 0}h2{font-size:25px;margin-top:56px}.hero{padding:8px 0 0}body{font-size:16px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{nav{display:none}.page{display:block}figure{break-inside:avoid}}
</style></head><body>
<header class="hero"><h1 class="vh">Robotics experiment</h1><img src="${svg('hero')}" alt="${alt}"></header>
<div class="page"><nav aria-label="Sections">${nav.join('')}</nav><main>${body}</main></div>
</body></html>`);
console.log(nav.length, 'sections,', (body.match(/<figure/g) || []).length + 1, 'figures');
