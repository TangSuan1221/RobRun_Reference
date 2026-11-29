/* 无浏览器冒烟测试：用最小 DOM 桩跑通 app.js 的全部渲染路径，验证无运行时异常。
   用法：node ui_audit/preview/smoke_test.js */
'use strict';

function mk(tag) {
  const e = {
    tagName: tag || 'div', style: {}, dataset: {}, children: [],
    classList: { add() {}, remove() {}, toggle() {}, contains() { return false; } },
    appendChild(c) { this.children.push(c); return c; },
    addEventListener() {}, removeEventListener() {},
    querySelector() { return null; }, querySelectorAll() { return []; },
    _h: '', _t: '', value: '', onclick: null,
    get innerHTML() { return this._h; }, set innerHTML(v) { this._h = v; },
    get textContent() { return this._t; }, set textContent(v) { this._t = v; },
    clientWidth: 1200, clientHeight: 700, offsetWidth: 1200, offsetHeight: 700,
  };
  return e;
}

const cache = new Map();
const modesBtns = ['range', 'heat', 'comps', 'tokens', 'spec'].map(m => {
  const b = mk('button'); b.dataset.m = m; return b;
});

global.document = {
  querySelector(sel) {
    if (!cache.has(sel)) cache.set(sel, mk('div'));
    return cache.get(sel);
  },
  querySelectorAll(sel) {
    if (sel === '#modes button') return modesBtns;
    return [];
  },
  getElementById(id) { return this.querySelector('#' + id); },
  createElement(t) { return mk(t); },
  addEventListener() {},
};
global.window = {
  RR_UI: null, addEventListener() {}, removeEventListener() {},
};
global.__data = require('../out/ui_data.js');

if (!global.window.RR_UI) throw new Error('ui_data.js 未产出 window.RR_UI');

const t0 = Date.now();
require('./app.js');
console.log('✔ app.js 载入并完成首屏渲染 (%d ms)', Date.now() - t0);

const get = id => cache.get(id.startsWith('#') ? id : '#' + id);

// 逐个模式切换
for (const b of modesBtns.slice(1)) {
  b.onclick();
  const pane = get('#pane');
  console.log('✔ 模式 ' + b.dataset.m + ' → pane 内容 ' + (pane.innerHTML || '').length + ' 字符');
}

// 交互控件
['#btnDepth', '#btnGrid', '#btnLabels', '#btnSafe', '#btnFit'].forEach(sel => {
  const e = get(sel);
  if (!e || !e.onclick) throw new Error('控件未绑定 onclick: ' + sel);
  e.onclick({ target: e });
});
console.log('✔ 5 个控件 onclick 全部可执行');

// 回到 range 并检查画布是否真的产出了组件框
modesBtns[0].onclick();
const cv = get('#cv');
console.log('✔ range 模式画布子节点数 = %d', (cv.children || []).length);
console.log('✔ 顶栏统计：%s', (get('#stats').innerHTML || '').replace(/<[^>]+>/g, ' ').trim());
console.log('✔ 详情面板：%d 字符', (get('#detail').innerHTML || '').length);
console.log('\n全部通过（总耗时 %d ms）', Date.now() - t0);
