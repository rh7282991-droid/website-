/* Jhenaidah Bar Association — front-end language switcher (English <-> Bangla).
   Public pages only. The admin dashboard (admin.html) is not affected. */
(function () {
  'use strict';

  var DICT = window.JBA_I18N_BN || {};
  var STORE = 'jba_lang';
  var SUFFIX = ' | Jhenaidah Bar Association';
  var SKIP_TAGS = { SCRIPT: 1, STYLE: 1, NOSCRIPT: 1, TEXTAREA: 1, CODE: 1, PRE: 1, SVG: 1 };
  var ATTRS = ['placeholder', 'title', 'aria-label', 'alt'];
  var BN_MONTHS = ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন',
                   'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'];

  function bnNum(v) {
    return String(v).replace(/[0-9]/g, function (d) { return '০১২৩৪৫৬৭৮৯'.charAt(+d); });
  }

  function bnCount(text) {
    var m = /^Showing (\d+)[-–](\d+) of (\d+)$/.exec(text);
    if (m) return 'মোট ' + bnNum(m[3]) + 'টির মধ্যে ' + bnNum(m[1]) + '-' + bnNum(m[2]);
    m = /^Showing (\d+) of (\d+)$/.exec(text);
    if (m) return 'মোট ' + bnNum(m[2]) + 'টির মধ্যে ' + bnNum(m[1]) + 'টি';
    m = /^No member found for “(.*)”\.?$/.exec(text);
    if (m) return '“' + m[1] + '” নামে কোনো সদস্য পাওয়া যায়নি।';
    m = /^No member found with ID (.+)\.$/.exec(text);
    if (m) return 'আইডি ' + m[1] + ' দিয়ে কোনো সদস্য পাওয়া যায়নি।';
    return null;
  }

  function bnInt(text) {
    return /^\d{1,3}$/.test(text) ? bnNum(text) : null;
  }

  function bnDate(text) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(text);
    if (!m) return null;
    var mo = parseInt(m[2], 10);
    if (mo < 1 || mo > 12) return null;
    return bnNum(parseInt(m[3], 10)) + ' ' + BN_MONTHS[mo - 1] + ' ' + bnNum(m[1]);
  }
  var keys = Object.keys(DICT).sort(function (a, b) { return b.length - a.length; });

  function readLang() {
    try { return localStorage.getItem(STORE) === 'bn' ? 'bn' : 'en'; } catch (e) { return 'en'; }
  }
  function saveLang(l) {
    try { localStorage.setItem(STORE, l); } catch (e) {}
  }

  function lookup(text) {
    if (!text) return null;
    text = text.replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim();
    if (Object.prototype.hasOwnProperty.call(DICT, text)) return DICT[text];
    // compound headings such as "Annual Sports … | Notice | Jhenaidah Bar Association"
    if (text.indexOf(' | ') > -1) {
      var parts = text.split(' | ');
      var out = [], changed = false;
      for (var p = 0; p < parts.length; p++) {
        var seg = parts[p].trim();
        if (Object.prototype.hasOwnProperty.call(DICT, seg)) { out.push(DICT[seg]); changed = true; }
        else out.push(seg);
      }
      if (changed) return out.join(' | ');
    }
    // list tables truncate text with "…" — match the full source string by prefix
    if (text.slice(-1) === '…' || text.slice(-3) === '...') {
      var stem = text.replace(/(…|\.\.\.)$/, '').trim();
      if (Object.prototype.hasOwnProperty.call(DICT, stem)) return DICT[stem];
      for (var i = 0; i < keys.length; i++) {
        if (keys[i].length >= stem.length && keys[i].indexOf(stem) === 0) return DICT[keys[i]];
      }
    }
    return null;
  }

  function skipEl(el) {
    if (SKIP_TAGS[el.tagName]) return true;
    if (el.getAttribute('data-no-i18n') !== null) return true;
    if (el.classList && (el.classList.contains('lang-toggle') || el.classList.contains('no-i18n'))) return true;
    if (el.isContentEditable) return true;
    return false;
  }

  function eachText(root, cb) {
    for (var n = root.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 3) {
        if (n.nodeValue && n.nodeValue.trim()) cb(n);
      } else if (n.nodeType === 1 && !skipEl(n)) {
        eachText(n, cb);
      }
    }
  }

  function applyText(node, bn) {
    if (node.__i18nEn === undefined) node.__i18nEn = node.nodeValue;
    var raw = node.__i18nEn;
    if (!bn) { if (node.nodeValue !== raw) node.nodeValue = raw; return; }
    var lead = raw.match(/^\s*/)[0];
    var trail = raw.match(/\s*$/)[0];
    var core = raw.trim();
    var t = lookup(core) || bnCount(core) || bnDate(core) || bnInt(core);
    var next = t ? lead + t + trail : raw;
    if (node.nodeValue !== next) node.nodeValue = next;
  }

  function applyAttrs(el, bn) {
    if (!el.getAttribute) return;
    for (var i = 0; i < ATTRS.length; i++) {
      var name = ATTRS[i];
      if (!el.hasAttribute(name)) continue;
      if (name === 'value' && el.tagName !== 'INPUT') continue;
      if (name === 'value' && (el.type === 'hidden' || el.type === 'submit')) continue;
      el.__i18nAttr = el.__i18nAttr || {};
      if (el.__i18nAttr[name] === undefined) el.__i18nAttr[name] = el.getAttribute(name);
      var raw = el.__i18nAttr[name];
      if (!raw || !raw.trim()) continue;
      var t = bn ? lookup(raw.trim()) : null;
      var next = t || raw;
      if (el.getAttribute(name) !== next) el.setAttribute(name, next);
    }
  }

  function eachElWithAttrs(root, cb) {
    if (root.nodeType === 1) cb(root);
    var list = root.querySelectorAll ? root.querySelectorAll('[placeholder],[title],[aria-label],[alt],input[value]') : [];
    for (var i = 0; i < list.length; i++) cb(list[i]);
  }

  function paint(bn, scope) {
    var root = scope || document.body;
    if (!root) return;
    eachText(root, function (n) { applyText(n, bn); });
    eachElWithAttrs(root, function (el) { applyAttrs(el, bn); });
    if (!scope) {
      if (document.title) {
        if (window.__i18nTitleEn === undefined) window.__i18nTitleEn = document.title;
        var t = bn ? lookup(window.__i18nTitleEn.trim()) : null;
        document.title = t || window.__i18nTitleEn;
      }
    }
  }

  function syncButtons(lang) {
    var btns = document.querySelectorAll('.lang-toggle');
    for (var i = 0; i < btns.length; i++) {
      var opts = btns[i].querySelectorAll('[data-lang]');
      for (var j = 0; j < opts.length; j++) {
        if (opts[j].getAttribute('data-lang') === lang) opts[j].classList.add('is-on');
        else opts[j].classList.remove('is-on');
      }
      btns[i].setAttribute('data-active', lang);
      btns[i].setAttribute('aria-label', lang === 'bn' ? 'Switch to English' : 'বাংলায় দেখুন');
    }
  }

  function setLang(lang, scope) {
    var bn = lang === 'bn';
    document.documentElement.setAttribute('lang', bn ? 'bn' : 'en');
    if (document.body) document.body.classList.toggle('lang-bn', bn);
    paint(bn, scope || null);
    syncButtons(lang);
  }

  function toggle() {
    var next = readLang() === 'bn' ? 'en' : 'bn';
    saveLang(next);
    setLang(next);
  }

  function init() {
    setLang(readLang());
    var btns = document.querySelectorAll('.lang-toggle');
    for (var i = 0; i < btns.length; i++) btns[i].addEventListener('click', function (e) {
      e.preventDefault();
      toggle();
    });
    // translate content injected later (search results, filters, etc.)
    if (window.MutationObserver) {
      var obs = new MutationObserver(function (records) {
        if (readLang() !== 'bn') return;
        for (var r = 0; r < records.length; r++) {
          var added = records[r].addedNodes;
          for (var k = 0; k < added.length; k++) {
            var node = added[k];
            if (node.nodeType === 1 && !skipEl(node)) {
              eachText(node, function (n) { applyText(n, true); });
              eachElWithAttrs(node, function (el) { applyAttrs(el, true); });
            } else if (node.nodeType === 3) {
              applyText(node, true);
            }
          }
        }
      });
      obs.observe(document.body, { childList: true, subtree: true });
    }
  }

  window.JBAi18n = { setLang: function (l) { saveLang(l); setLang(l); }, lang: readLang };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
