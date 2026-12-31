/* Tutorveda document viewer with rotate.
   DocView.open({ url, title, isPdf, onSave(blob) }) shows a document in a dialog.
   Photos can be turned left or right; "Save" bakes the rotation into a new JPEG
   and hands it to onSave, which uploads it. PDFs open view-only. */
(function(){
  const css = `
#dv{border:0;border-radius:18px;padding:0;width:min(94vw,760px);max-height:94vh;box-shadow:0 30px 80px rgba(0,0,0,.4);font-family:inherit}
#dv::backdrop{background:rgba(15,23,42,.7)}
#dv .dvh{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 16px;border-bottom:1px solid #e2e8f0}
#dv .dvh b{font-size:16px;color:#0f172a}
#dv .dvx{border:0;background:#f1f5f9;width:36px;height:36px;border-radius:50%;font-size:20px;cursor:pointer;line-height:1}
#dv .dvbox{height:min(62vh,560px);background:#0f172a;display:grid;place-items:center;overflow:hidden;position:relative}
#dv .dvbox img{max-width:100%;max-height:100%;transition:transform .25s ease;background:#fff}
#dv .dvbox iframe{width:100%;height:100%;border:0;background:#fff}
#dv .dvmsg{color:#cbd5e1;font-weight:600;text-align:center;padding:20px}
#dv .dvt{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:12px 16px;border-top:1px solid #e2e8f0}
#dv .dvt button,#dv .dvt a{height:40px;border-radius:10px;border:1px solid #cbd5e1;background:#f8fafc;font-size:15px;font-weight:600;cursor:pointer;padding:0 14px;color:#0f172a;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
#dv .dvt .dvsave{background:#0ea5e9;border-color:#0ea5e9;color:#fff;margin-left:auto}
#dv .dvt .dvsave:disabled{opacity:.5;cursor:default}
#dv .dvnote{width:100%;font-size:13px;color:#64748b;margin:0}
#dv .dvnote.bad{color:#b91c1c;font-weight:600}
#dv .dvnote.ok{color:#047857;font-weight:600}`;
  let dlg, img, box, note, saveBtn, rot = 0, cur = null, objUrl = null;

  function build(){
    const st = document.createElement('style'); st.textContent = css; document.head.append(st);
    dlg = document.createElement('dialog'); dlg.id = 'dv';
    dlg.innerHTML = `<div class="dvh"><b id="dvt"></b><button type="button" class="dvx" aria-label="Close">\u00d7</button></div>
      <div class="dvbox"></div>
      <div class="dvt">
        <button type="button" data-r="-90" title="Rotate left">\u21ba Left</button>
        <button type="button" data-r="90" title="Rotate right">\u21bb Right</button>
        <a target="_blank" rel="noopener" class="dvopen">Open full size</a>
        <button type="button" class="dvsave" disabled>Save rotation</button>
        <p class="dvnote"></p>
      </div>`;
    document.body.append(dlg);
    box = dlg.querySelector('.dvbox'); note = dlg.querySelector('.dvnote'); saveBtn = dlg.querySelector('.dvsave');
    dlg.querySelector('.dvx').onclick = close;
    dlg.addEventListener('close', cleanup);
    dlg.addEventListener('click', e => { if(e.target === dlg) close(); });
    dlg.querySelectorAll('[data-r]').forEach(b => b.onclick = () => turn(+b.dataset.r));
    saveBtn.onclick = save;
  }
  function msg(text, cls){ note.className = 'dvnote ' + (cls || ''); note.textContent = text; }
  function turn(d){
    if(!img) return;
    rot = ((rot + d) % 360 + 360) % 360;
    const side = rot % 180 !== 0;
    // when sideways, shrink so the turned photo still fits the box
    const s = side ? Math.min(1, box.clientHeight / (img.clientWidth || 1), box.clientWidth / (img.clientHeight || 1)) : 1;
    img.style.transform = `rotate(${rot}deg) scale(${s})`;
    saveBtn.disabled = rot === 0 || !cur.onSave;
    msg(rot === 0 ? '' : (cur.onSave ? 'Press \u201cSave rotation\u201d to keep it this way.' : ''));
  }
  async function save(){
    if(!img || rot === 0 || !cur.onSave) return;
    saveBtn.disabled = true; msg('\u23f3 Saving\u2026');
    try{
      const w = img.naturalWidth, h = img.naturalHeight;
      const k = Math.min(1, 2200 / Math.max(w, h));
      const side = rot % 180 !== 0;
      const c = document.createElement('canvas');
      c.width = Math.round((side ? h : w) * k); c.height = Math.round((side ? w : h) * k);
      const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
      g.translate(c.width / 2, c.height / 2); g.rotate(rot * Math.PI / 180);
      g.drawImage(img, -w * k / 2, -h * k / 2, w * k, h * k);
      const blob = await new Promise((res, rej) => c.toBlob(b => b ? res(b) : rej(new Error('Could not process this photo.')), 'image/jpeg', 0.85));
      await cur.onSave(blob);
      msg('\u2713 Saved. The document is now the right way up.', 'ok');
      setTimeout(close, 900);
    }catch(e){
      msg('\u26a0 ' + (e && e.message || e), 'bad'); saveBtn.disabled = false;
    }
  }
  function cleanup(){ if(objUrl){ URL.revokeObjectURL(objUrl); objUrl = null; } box.innerHTML = ''; img = null; }
  function close(){ if(dlg.open) dlg.close(); }

  async function open(o){
    if(!dlg) build();
    cur = o; rot = 0; cleanup();
    dlg.querySelector('#dvt').textContent = o.title || 'Document';
    dlg.querySelector('.dvopen').href = o.url;
    saveBtn.disabled = true; saveBtn.hidden = !o.onSave || o.isPdf;
    dlg.querySelectorAll('[data-r]').forEach(b => b.hidden = !!o.isPdf);
    msg(o.isPdf ? 'This is a PDF. To turn it, use the rotate button inside the PDF viewer, or ask the tutor for a photo instead.' : '');
    if(!dlg.open) dlg.showModal();
    if(o.isPdf){ box.innerHTML = `<iframe title="Document"></iframe>`; box.firstChild.src = o.url; return; }
    box.innerHTML = '<p class="dvmsg">\u23f3 Loading\u2026</p>';
    try{
      const r = await fetch(o.url); if(!r.ok) throw new Error('Could not load the document.');
      objUrl = URL.createObjectURL(await r.blob());
      img = new Image(); img.alt = o.title || 'Document';
      await new Promise((res, rej) => { img.onload = res; img.onerror = () => rej(new Error('Could not show this file.')); img.src = objUrl; });
      box.innerHTML = ''; box.append(img);
    }catch(e){ box.innerHTML = ''; const p = document.createElement('p'); p.className = 'dvmsg'; p.textContent = '\u26a0 ' + (e.message || e); box.append(p); }
  }
  window.DocView = { open };
})();
