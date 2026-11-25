/* PACE Learning bridge (GitHub trial build only). Records that this workshop was opened and,
   when its end-of-session check is passed, that the app is complete. Progress lives in this
   browser only (localStorage key pace-learning-progress-v1), where the hub reads it. */
(function(){
  var W = window.PACE_WORKSHOP, K = 'pace-learning-progress-v1', ls;
  try { ls = window.localStorage; } catch (e) { return; }
  var orig = Storage.prototype.setItem, lastTouch = 0;
  function rd(){ try { return JSON.parse(ls.getItem(K) || '{}') || {}; } catch (e) { return {}; } }
  function mark(field){
    var p = rd(), r = p[W.id] = p[W.id] || {}, now = new Date().toISOString(), first = field && !r[field];
    if (first) r[field] = now; r.last = now;
    try { orig.call(ls, K, JSON.stringify(p)); } catch (e) {}
    if (first && field === 'app') done();
  }
  function check(k, raw){
    var v; try { v = JSON.parse(raw); } catch (e) { return; }
    if (W.rule === 'quiz' && k === 'quiz') { var t = document.querySelectorAll('#quiz fieldset[data-q]').length; if (t && v / t >= 0.8) return mark('app'); }
    if (W.rule === 'tt' && k === 'tt' && v >= W.min) return mark('app');
    if (W.rule === 'c6' && k === 'c6' && v && v.task >= 0) return mark('app');
    if (Date.now() - lastTouch > 15000) { lastTouch = Date.now(); mark(null); }
  }
  Storage.prototype.setItem = function(k, v){
    orig.apply(this, arguments);
    try { if (this === ls && String(k).indexOf(W.prefix) === 0) check(String(k).slice(W.prefix.length), v); } catch (e) {}
  };
  function done(){
    var t = document.createElement('div');
    t.className = 'pl-done'; t.setAttribute('role', 'status');
    t.innerHTML = '<b>' + W.title + ' is complete.</b> It is saved on your journey. <a href="../#journey">Back to my journey</a> <button type="button" aria-label="Close">×</button>';
    t.querySelector('button').onclick = function(){ t.remove(); };
    document.body.appendChild(t);
  }
  function addBack(){
    var w = document.querySelector('.top .wrap'); if (!w || document.querySelector('.pl-back')) return;
    var a = document.createElement('a'); a.className = 'pl-back'; a.href = '../#journey';
    a.innerHTML = '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true"><path d="M16 10H5M9 5l-5 5 5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg> My journey';
    w.insertBefore(a, w.firstChild);
  }
  var css = document.createElement('style');
  css.textContent = '.pl-back{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:6px 12px;border:1px solid rgba(255,255,255,.35);border-radius:8px;color:var(--on-navy,#fff);text-decoration:none;font-size:14px;white-space:nowrap}.pl-back:hover{background:rgba(255,255,255,.1)}'
    + '.pl-done{position:fixed;left:50%;bottom:calc(16px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:50;background:var(--navy,#1F1B4F);color:var(--on-navy,#fff);padding:14px 44px 14px 18px;border-radius:12px;max-width:calc(100% - 32px);width:max-content;font-size:15px;line-height:1.45;box-shadow:0 6px 24px rgba(0,0,0,.25)}'
    + '.pl-done a{color:inherit;font-weight:700}.pl-done button{position:absolute;top:6px;right:6px;width:36px;height:36px;border:0;background:transparent;color:inherit;font-size:22px;cursor:pointer;border-radius:8px}';
  document.head.appendChild(css);
  mark('open');
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addBack); else addBack();
})();
