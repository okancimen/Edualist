(function () {
  // Inject styles once
  if (!document.getElementById('scw-styles')) {
    const s = document.createElement('style');
    s.id = 'scw-styles';
    s.textContent = `
.scw{background:rgba(255,255,255,.75);backdrop-filter:blur(16px) saturate(120%);-webkit-backdrop-filter:blur(16px) saturate(120%);border:1px solid rgba(255,255,255,.45);box-shadow:0 4px 12px hsla(212,66%,13%,.06);border-radius:16px;padding:1.75rem 2rem;margin:2.5rem 0;border-top:3px solid hsl(43,60%,52%)}
.scw-head{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:.5rem;margin-bottom:1.25rem}
.scw-title{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.3rem;font-weight:700;color:hsl(212,66%,13%)}
.scw-link{font-size:.8rem;color:hsl(43,60%,44%);font-weight:600;text-decoration:none;border-bottom:1px solid hsla(43,60%,52%,.35);transition:border-color .2s}
.scw-link:hover{border-color:hsl(43,60%,52%)}
.scw-fields{display:grid;grid-template-columns:1fr 1fr auto;gap:.85rem;align-items:end}
@media(max-width:600px){.scw-fields{grid-template-columns:1fr}}
.scw-fl{font-size:.75rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:hsl(215,15%,20%);display:block;margin-bottom:.3rem}
.scw-sw{position:relative}
.scw-sw::after{content:'▾';position:absolute;right:.8rem;top:50%;transform:translateY(-50%);pointer-events:none;color:hsl(212,66%,13%);font-size:.85rem}
.scw-sel{width:100%;padding:.65rem .9rem;border:1.5px solid hsla(212,66%,13%,.14);border-radius:10px;background:#fff;color:hsl(215,25%,15%);font-size:.92rem;appearance:none;-webkit-appearance:none;cursor:pointer;outline:none;font-family:inherit;transition:border-color .2s,box-shadow .2s}
.scw-sel:focus{border-color:hsl(43,60%,52%);box-shadow:0 0 0 3px hsla(43,60%,52%,.12)}
.scw-sel:disabled{opacity:.4;cursor:not-allowed}
.scw-btn{padding:.65rem 1.4rem;background:hsl(212,66%,13%);color:#fff;border:none;border-radius:10px;font-size:.9rem;font-weight:600;cursor:pointer;white-space:nowrap;font-family:inherit;transition:background .2s,transform .15s,box-shadow .2s;letter-spacing:.02em}
.scw-btn:hover{background:hsl(212,66%,22%);transform:translateY(-1px);box-shadow:0 6px 16px hsla(212,66%,13%,.14)}
.scw-btn:disabled{opacity:.45;cursor:not-allowed;transform:none;box-shadow:none}
.scw-result{margin-top:1.25rem;padding-top:1.25rem;border-top:1px solid hsla(212,66%,13%,.08);display:none}
.scw-result.show{display:block;animation:scwFade .35s ease}
@keyframes scwFade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
.scw-nums{display:grid;grid-template-columns:1fr 1fr;gap:.85rem;margin-bottom:1rem}
@media(max-width:500px){.scw-nums{grid-template-columns:1fr}}
.scw-metric{background:hsla(212,66%,13%,.03);border-radius:10px;padding:1rem 1.1rem;border:1px solid hsla(212,66%,13%,.07)}
.scw-metric.hl{background:hsla(43,60%,52%,.08);border-color:hsla(43,60%,52%,.2)}
.scw-mlbl{font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:hsl(215,15%,20%);margin-bottom:.3rem}
.scw-mval{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.3rem;font-weight:700;color:hsl(212,66%,13%);line-height:1.2}
.scw-msub{font-size:.76rem;color:hsl(215,15%,20%);margin-top:.2rem}
.scw-chart{margin-bottom:.6rem}
.scw-crow{margin-bottom:.75rem}
.scw-clrow{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:.3rem}
.scw-clbl{font-size:.82rem;font-weight:600;color:hsl(212,66%,13%)}
.scw-cval{font-size:.77rem;color:hsl(215,15%,20%)}
.scw-cbg{background:hsla(212,66%,13%,.07);border-radius:50px;height:10px;overflow:hidden}
.scw-cbar{height:100%;border-radius:50px;transition:width .65s cubic-bezier(.25,1,.5,1)}
.scw-cbar.d{background:linear-gradient(90deg,hsl(43,60%,52%),hsl(43,70%,45%))}
.scw-cbar.t{background:linear-gradient(90deg,hsl(212,40%,55%),hsl(212,40%,45%))}
.scw-badge{display:inline-flex;align-items:center;gap:.35rem;background:hsla(43,60%,52%,.12);color:hsl(43,60%,44%);font-weight:700;padding:.35rem .85rem;border-radius:50px;border:1px solid hsla(43,60%,52%,.25);font-size:.88rem;margin-top:.75rem}
.scw-note{font-size:.75rem;color:hsl(215,15%,20%);margin-top:.85rem;line-height:1.55;padding-top:.75rem;border-top:1px solid hsla(212,66%,13%,.07)}
    `;
    document.head.appendChild(s);
  }

  const KUR = (typeof SALARY_DATA !== 'undefined') ? SALARY_DATA.aed_tl : 13.65;

  function fmt(n, lang) {
    return n.toLocaleString(lang === 'en' ? 'en-US' : 'tr-TR');
  }

  function buildWidget(el) {
    const sectorId = el.dataset.sector;
    const lang     = el.dataset.lang || 'tr';
    const isTr     = lang === 'tr';

    if (typeof SALARY_DATA === 'undefined') {
      el.innerHTML = '';
      return;
    }

    const sector = SALARY_DATA.sectors.find(s => s.id === sectorId);
    if (!sector) return;

    const uid = 'scw_' + sectorId + '_' + Math.random().toString(36).slice(2, 7);
    const calcUrl  = isTr ? '/dubai-maas-hesaplayici/' : '/en/dubai-salary-calculator/';
    const calcText = isTr ? 'Tüm sektörler →' : 'All sectors →';
    const title    = isTr
      ? '💰 Maaş Hesaplayıcı — ' + sector.tr
      : '💰 Salary Calculator — ' + sector.en;

    const lPos  = isTr ? 'Pozisyon'         : 'Position';
    const lLvl  = isTr ? 'Deneyim / Seviye' : 'Experience / Level';
    const lBtn  = isTr ? 'Hesapla'          : 'Calculate';
    const lSel1 = isTr ? '— Seçin —'        : '— Select —';
    const lSel2 = isTr ? '— Önce pozisyon —' : '— Select position first —';
    const lAed  = isTr ? 'Dubai Maaşı'       : 'Dubai Salary';
    const lTl   = isTr ? 'TL Karşılığı'      : 'TRY Equivalent';
    const lSub  = isTr ? 'AED/ay · net, vergisiz' : 'AED/month · net, tax-free';
    const lDub  = isTr ? '🇦🇪 Dubai'          : '🇦🇪 Dubai';
    const lTur  = isTr ? '🇹🇷 Türkiye (tahmini)' : '🇹🇷 Turkey (estimate)';
    const lNote = isTr
      ? 'Maaş bantları LinkedIn, Bayt.com ve sektör rehberlerinden derlenmiştir. 1 AED = ' + KUR.toFixed(2) + ' TL.'
      : 'Salary ranges sourced from LinkedIn, Bayt.com and industry guides. 1 AED = ' + KUR.toFixed(2) + ' TRY.';

    el.innerHTML = `
<div class="scw">
  <div class="scw-head">
    <span class="scw-title">${title}</span>
    <a class="scw-link" href="${calcUrl}">${calcText}</a>
  </div>
  <div class="scw-fields">
    <div>
      <label class="scw-fl" for="${uid}_pos">${lPos}</label>
      <div class="scw-sw">
        <select class="scw-sel" id="${uid}_pos">
          <option value="">${lSel1}</option>
          ${sector.positions.map(p => `<option value="${p.id}">${isTr ? p.tr : p.en}</option>`).join('')}
        </select>
      </div>
    </div>
    <div>
      <label class="scw-fl" for="${uid}_lvl">${lLvl}</label>
      <div class="scw-sw">
        <select class="scw-sel" id="${uid}_lvl" disabled>
          <option value="">${lSel2}</option>
        </select>
      </div>
    </div>
    <button class="scw-btn" id="${uid}_btn" disabled>${lBtn}</button>
  </div>
  <div class="scw-result" id="${uid}_res">
    <div class="scw-nums">
      <div class="scw-metric hl">
        <div class="scw-mlbl">${lAed}</div>
        <div class="scw-mval" id="${uid}_aed">—</div>
        <div class="scw-msub">${lSub}</div>
      </div>
      <div class="scw-metric">
        <div class="scw-mlbl">${lTl}</div>
        <div class="scw-mval" id="${uid}_tl">—</div>
        <div class="scw-msub">1 AED = ${KUR} TL</div>
      </div>
    </div>
    <div class="scw-chart">
      <div class="scw-crow">
        <div class="scw-clrow"><span class="scw-clbl">${lDub}</span><span class="scw-cval" id="${uid}_dval">—</span></div>
        <div class="scw-cbg"><div class="scw-cbar d" id="${uid}_dbar" style="width:0%"></div></div>
      </div>
      <div class="scw-crow">
        <div class="scw-clrow"><span class="scw-clbl">${lTur}</span><span class="scw-cval" id="${uid}_tval">—</span></div>
        <div class="scw-cbg"><div class="scw-cbar t" id="${uid}_tbar" style="width:0%"></div></div>
      </div>
    </div>
    <div class="scw-badge" id="${uid}_badge">—</div>
    <div class="scw-note">${lNote}</div>
  </div>
</div>`;

    const posEl = el.querySelector('#' + uid + '_pos');
    const lvlEl = el.querySelector('#' + uid + '_lvl');
    const btnEl = el.querySelector('#' + uid + '_btn');
    const resEl = el.querySelector('#' + uid + '_res');

    posEl.addEventListener('change', () => {
      const pos = sector.positions.find(p => p.id === posEl.value);
      lvlEl.innerHTML = `<option value="">${lSel1}</option>`;
      lvlEl.disabled  = !pos;
      btnEl.disabled  = true;
      resEl.classList.remove('show');
      if (!pos) return;
      pos.levels.forEach((l, i) => {
        const o = document.createElement('option');
        o.value = i;
        o.textContent = isTr ? l.tr : l.en;
        lvlEl.appendChild(o);
      });
    });

    lvlEl.addEventListener('change', () => {
      btnEl.disabled = !(lvlEl.value !== '');
    });

    btnEl.addEventListener('click', () => {
      const pos   = sector.positions.find(p => p.id === posEl.value);
      const level = pos.levels[parseInt(lvlEl.value)];
      const aMin  = level.aed_min;
      const aMax  = level.aed_max;
      const tMin  = Math.round(aMin * KUR / 1000) * 1000;
      const tMax  = Math.round(aMax * KUR / 1000) * 1000;
      const rMin  = level.trk_min;
      const rMax  = level.trk_max;
      const dMid  = (tMin + tMax) / 2;
      const rMid  = (rMin + rMax) / 2;
      const scale = Math.max(dMid, rMid);

      el.querySelector('#' + uid + '_aed').textContent = fmt(aMin, lang) + ' – ' + fmt(aMax, lang) + ' AED';
      el.querySelector('#' + uid + '_tl').textContent  = fmt(tMin, lang) + ' – ' + fmt(tMax, lang) + (isTr ? ' TL' : ' TRY');
      el.querySelector('#' + uid + '_dval').textContent = fmt(tMin, lang) + ' – ' + fmt(tMax, lang) + (isTr ? ' TL' : ' TRY');
      el.querySelector('#' + uid + '_tval').textContent = fmt(rMin, lang) + ' – ' + fmt(rMax, lang) + (isTr ? ' TL (tahmini)' : ' TRY (est.)');

      const dbar = el.querySelector('#' + uid + '_dbar');
      const tbar = el.querySelector('#' + uid + '_tbar');
      dbar.style.width = '0%';
      tbar.style.width = '0%';
      requestAnimationFrame(() => requestAnimationFrame(() => {
        dbar.style.width = Math.round((dMid / scale) * 100) + '%';
        tbar.style.width = Math.round((rMid  / scale) * 100) + '%';
      }));

      const mMin = (tMin / rMax).toFixed(1);
      const mMax = (tMax / rMin).toFixed(1);
      const mult = mMin === mMax ? mMin + '×' : mMin + ' – ' + mMax + '×';
      el.querySelector('#' + uid + '_badge').textContent =
        isTr ? '📈 Dubai ' + mult + ' daha fazla' : '📈 Dubai pays ' + mult + ' more';

      resEl.classList.add('show');
    });
  }

  function init() {
    document.querySelectorAll('[data-salary-widget]').forEach(buildWidget);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
