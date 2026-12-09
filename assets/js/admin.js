/* Jhenaidah Bar Association — CMS console
   Everything on the public site is driven by data/content.json.
   Saving here posts to the server, rewrites the JSON and rebuilds all pages. */
(function () {
  "use strict";

  var AUTH = "jba_auth";
  /* ---- login credentials (edit these two lines before deploying) ---- */
  var ADMIN_EMAIL = "admin@jba.org";
  var ADMIN_PASS = "jba2026";
  var app = document.getElementById("adminApp");
  var state = { data: null, view: "dashboard", peopleFilter: "executive", editing: null, dirty: false };

  /* ------------------------------------------------------------ helpers */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }
  function toast(msg, ok) {
    var t = document.getElementById("admToast");
    if (!t) return;
    t.textContent = msg;
    t.style.background = ok === false ? "#c0392b" : "#197659";
    t.classList.add("is-on");
    clearTimeout(t._h);
    t._h = setTimeout(function () { t.classList.remove("is-on"); }, 3000);
  }
  function api(path, body) {
    return fetch(path, body ? {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    } : {}).then(function (r) { return r.json(); });
  }


  /* ------------------------------------------------------- language toggle */
  var LANG_KEY = "jba_admin_lang";
  state.lang = (function () { try { return localStorage.getItem(LANG_KEY) || "en"; } catch (e) { return "en"; } })();
  var BN = {"Dashboard": "ড্যাশবোর্ড", "Accounts": "হিসাব", "Site Settings": "সাইট সেটিংস", "Pages": "পেজসমূহ", "Committee & Members": "কমিটি ও সদস্য", "Notices": "নোটিশ", "News": "খবর", "Events": "ইভেন্ট", "Office Staff": "অফিস স্টাফ", "Gallery": "গ্যালারি", "Links & Forms": "লিংক ও ফরম", "Election Commission": "নির্বাচন কমিশন", "Ex CEC": "সাবেক সিইসি", "CEC Message": "সিইসি বার্তা", "Video Gallery": "ভিডিও গ্যালারি", "Home slider": "হোম স্লাইডার", "Discipline Committee": "ডিসিপ্লিন কমিটি", "Speeches": "বক্তব্য", "Footer & Social": "ফুটার ও সোশ্যাল", "Actions": "কাজ", "Edit": "সম্পাদনা", "Delete": "মুছুন", "+ Add new": "+ নতুন যোগ করুন", "No records yet": "এখনো কোনো রেকর্ড নেই", "Publish changes": "পরিবর্তন প্রকাশ করুন", "Download content.json": "content.json ডাউনলোড", "View website": "ওয়েবসাইট দেখুন", "Logout": "লগআউট", "Cancel": "বাতিল", "Save": "সেভ", "Add": "যোগ", "Content Management": "কনটেন্ট ম্যানেজমেন্ট", "Manage every part of the website from here.": "এখান থেকেই সাইটের সব অংশ পরিচালনা করুন।", "Quick actions": "দ্রুত কাজ", "Members": "সদস্য", "Gallery images": "গ্যালারির ছবি", "Sign In": "সাইন ইন", "Email": "ইমেইল", "Password": "পাসওয়ার্ড", "Admin Console": "অ্যাডমিন কনসোল", "Content CMS": "কনটেন্ট সিএমএস", "Executive Committee": "কার্যনির্বাহী কমিটি", "Ex Executive": "সাবেক কার্যনির্বাহী", "Ex Executive Committee": "সাবেক কার্যনির্বাহী কমিটি", "Sub Committee": "উপ-কমিটি", "Member ID": "সদস্য আইডি", "Name": "নাম", "Full name": "পুরো নাম", "Designation": "পদবি", "List": "তালিকা", "Photo": "ছবি", "Phone": "ফোন", "E-mail": "ইমেইল", "Blood group": "রক্তের গ্রুপ", "Zilla": "জেলা", "Status": "স্ট্যাটাস", "Title": "শিরোনাম", "Date": "তারিখ", "Description": "বিবরণ", "Category": "ক্যাটাগরি", "Amount": "পরিমাণ", "Paid by": "পরিশোধ মাধ্যম", "Voucher / Ref": "ভাউচার / রেফ", "URL": "লিংক", "Caption": "ক্যাপশন", "Image file": "ছবির ফাইল", "Heading": "শিরোনাম", "Short line": "সংক্ষিপ্ত লাইন", "Tenure": "মেয়াদ", "Role": "ভূমিকা", "Note": "নোট", "Attachment": "সংযুক্তি", "Label": "লেবেল", "Value": "মান", "Link": "লিংক", "Body": "বিবরণ", "Message": "বার্তা", "Year": "বছর", "File": "ফাইল", "Association name": "সংগঠনের নাম", "Name (Bangla)": "নাম (বাংলা)", "Established": "প্রতিষ্ঠা", "Address": "ঠিকানা", "Telephone (landline)": "টেলিফোন (ল্যান্ডলাইন)", "Website": "ওয়েবসাইট", "Office hours": "অফিস সময়", "Copyright year": "কপিরাইট বছর", "Opening balance": "প্রারম্ভিক ব্যালেন্স", "Total expense": "মোট খরচ", "Shown (filter)": "দেখানো (ফিল্টার)", "Balance": "ব্যালেন্স", "Entries (filter)": "এন্ট্রি (ফিল্টার)", "Month": "মাস", "Search": "খুঁজুন", "Reset": "রিসেট", "Export CSV": "CSV এক্সপোর্ট", "+ Add expense": "+ খরচ যোগ করুন", "No expenses yet": "এখনো কোনো খরচ নেই", "All months": "সব মাস", "All categories": "সব ক্যাটাগরি", "All methods": "সব মাধ্যম", "Save opening": "সেভ করুন", "Delete expense": "খরচ মুছুন", "Every section of the website is editable here. Press": "সাইটের প্রতিটি অংশ এখানে সম্পাদনা করা যায়। সম্পাদনার পর", "after editing — the pages are rebuilt so all visitors see the update.": "চাপুন — পেজ রিবিল্ড হবে, ফলে সব দর্শক আপডেট দেখবেন।"};
  function translateDom(root) {
    if (state.lang !== "bn" || !root) return;
    var nodes = [], walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false), n;
    while ((n = walker.nextNode())) nodes.push(n);
    nodes.forEach(function (t) {
      var raw = t.nodeValue, s = raw.trim();
      if (!s) return;
      if (BN[s]) { t.nodeValue = raw.replace(s, BN[s]); return; }
      var m = s.match(/^(.+?) \((\d+)\)$/);
      if (m && BN[m[1]]) { t.nodeValue = raw.replace(s, BN[m[1]] + " (" + m[2] + ")"); }
    });
    root.querySelectorAll("[placeholder]").forEach(function (el) {
      var p = el.getAttribute("placeholder");
      if (p && BN[p.trim()]) el.setAttribute("placeholder", BN[p.trim()]);
    });
  }

  /* -------------------------------------------------------------- login */
  function loginView() {
    app.innerHTML =
      '<div class="adm-login"><div class="adm-login__card">' +
        '<div class="adm-login__brand"><img src="assets/img/logo.png" alt=""><div>' +
          "<b>Jhenaidah Bar Association</b><span>Admin Console</span></div></div>" +
        "<h1>Content Management</h1>" +
        '<p class="hint">Manage every part of the website from here.</p>' +
        '<form id="admLogin">' +
          '<div class="field"><label>Email</label><input type="email" id="admEmail" value="admin@jba.org" required></div>' +
          '<div class="field"><label>Password</label><input type="password" id="admPass" placeholder="Password" required></div>' +
          '<div id="admErr" style="display:none;color:#c0392b;font-size:13px;margin:-2px 0 10px"></div>' +
          '<button class="a-btn" style="width:100%;justify-content:center" type="submit">Sign In</button>' +
        "</form>" +
      "</div></div>";
    document.getElementById("admLogin").addEventListener("submit", function (e) {
      e.preventDefault();
      var em = document.getElementById("admEmail").value.trim().toLowerCase();
      var pw = document.getElementById("admPass").value;
      if (em !== ADMIN_EMAIL.toLowerCase() || pw !== ADMIN_PASS) {
        var er = document.getElementById("admErr");
        er.textContent = "Wrong e-mail or password.";
        er.style.display = "block";
        return;
      }
      sessionStorage.setItem(AUTH, "1");
      boot();
    });
  }

  /* ------------------------------------------------------------ sections */
  var NAV = [
    ["dashboard", "Dashboard"], ["accounts", "Accounts"], ["settings", "Site Settings"], ["pages", "Pages"],
    ["people", "Committee & Members"], ["notices", "Notices"], ["news", "News"],
    ["events", "Events"], ["staff", "Office Staff"], ["gallery", "Gallery"],
    ["links", "Links & Forms"], ["ec_members", "Election Commission"], ["ex_cec_members", "Ex CEC"], ["cec_message", "CEC Message"], ["videos", "Video Gallery"], ["hero", "Home slider"], ["disciplines", "Discipline Committee"],
    ["speeches", "Speeches"], ["payment", "Footer & Social"]
  ];

  var TABLE = {
    people: {
      title: "Committee & Members", key: "people",
      cols: [["id", "ID"], ["name", "Name"], ["role", "Designation"], ["committee", "List"], ["status", "Status"]],
      fields: [["id", "Member ID"], ["name", "Full name"], ["role", "Designation"],
               ["committee", "List", ["executive", "ex", "sub"]],
               ["status", "Member status", ["active", "defaulter", "dead", "justice", "retired", "transferred", "suspended", "sanad_suspended", "cancel", "gap", "inactive"]],
               ["photo", "Photo file (p01.jpg … p09.jpg)"], ["phone", "Phone"], ["email", "Email"],
               ["blood", "Blood group"], ["zilla", "Zilla"]]
    },
    notices: {
      title: "Notices", key: "notices",
      cols: [["title", "Title"], ["date", "Date"]],
      fields: [["title", "Notice title"], ["date", "Date (YYYY-MM-DD)"], ["desc", "Description", "textarea"],
               ["file", "Attachment link (PDF / file URL — optional)"]]
    },
    news: {
      title: "News", key: "news",
      cols: [["title", "Title"], ["date", "Date"]],
      fields: [["title", "News title"], ["date", "Date (YYYY-MM-DD)"], ["desc", "Description", "textarea"]]
    },
    events: {
      title: "Events", key: "events",
      cols: [["title", "Title"], ["date", "Event date"]],
      fields: [["title", "Event title"], ["date", "Event date (YYYY-MM-DD)"], ["desc", "Description", "textarea"]]
    },
    staff: {
      title: "Office Staff", key: "office_staff",
      cols: [["name", "Name"], ["role", "Designation"], ["phone", "Phone"]],
      fields: [["name", "Name"], ["role", "Designation"], ["phone", "Phone"],
               ["photo", "Photo file (assets/img/people/… — optional)"]]
    },
    links: {
      title: "Important Links", key: "links",
      cols: [["title", "Title"], ["url", "URL"]],
      fields: [["title", "Title"], ["url", "URL"]]
    },
    ec_members: {
      title: "Election Commission", key: "ec_members",
      cols: [["name", "Name"], ["role", "Designation"]],
      fields: [["name", "Name"], ["role", "Designation"], ["photo", "Photo file (assets/img/people/…)"], ["id", "Member ID"]]
    },
    ex_cec_members: {
      title: "Ex CEC", key: "ex_cec_members",
      cols: [["name", "Name"], ["role", "Designation"], ["tenure", "Tenure"]],
      fields: [["name", "Name"], ["role", "Designation"], ["tenure", "Tenure (e.g. 2023-2024)"], ["photo", "Photo file (assets/img/people/…)"], ["id", "Member ID"]]
    },
    videos: {
      title: "Video Gallery", key: "videos",
      cols: [["title", "Title"], ["url", "Link"]],
      fields: [["title", "Title"], ["url", "Video link (YouTube etc.)"], ["thumb", "Thumbnail (assets/img/… )"]]
    },
    hero: {
      title: "Home slider", key: "hero",
      cols: [["img", "Image"], ["title", "Caption"]],
      fields: [["img", "Image file in assets/img/ (e.g. slide-1.jpg)"], ["title", "Caption (optional)"]]
    },
    forms: {
      title: "Forms Download", key: "forms",
      cols: [["title", "Title"], ["url", "File URL"]],
      fields: [["title", "Title"], ["url", "File URL"]]
    }
  };

  function shell(content, heading) {
    return (
      '<div class="adm">' +
        '<aside class="adm__side">' +
          '<div class="adm__brand"><img src="assets/img/logo.png" alt=""><div><b>Jhenaidah Bar Association</b><span>Admin Console</span></div></div>' +
          '<nav class="adm__nav">' + NAV.map(function (n) {
            return '<a href="#" data-view="' + n[0] + '" class="' + (state.view === n[0] ? "is-active" : "") + '">' + n[1] + "</a>";
          }).join("") + "</nav>" +
          '<div class="adm__sidefoot">Content CMS</div>' +
        "</aside>" +
        '<div class="adm__main">' +
          '<div class="adm__top"><h1>' + esc(heading) + "</h1>" +
            '<div class="actions">' +
              '<button class="a-btn" id="admPublish">' + (state.static ? "Download content.json" : "Publish changes") + '</button>' +
              '<button class="a-btn a-btn--ghost" id="admLang">' + (state.lang === "bn" ? "English" : "বাংলা") + '</button>' +
              '<a class="a-btn a-btn--ghost" href="index.html" target="_blank">View website</a>' +
              '<button class="a-btn a-btn--ghost" id="admLogout">Logout</button>' +
            "</div></div>" +
          (state.static ? '<div style="margin:0 26px 0;padding:10px 14px;background:#fff6e5;border:1px solid #f0d7a8;border-radius:6px;color:#8a5b00;font-size:13.5px">Static hosting detected — pages are served as files, so saving and image upload need a Python host. Edit here, then press <b>Download content.json</b> and replace <code>data/content.json</code> in your repo (Vercel will rebuild).</div>' : "") +
          '<div class="adm__content">' + content + "</div>" +
        "</div>" +
      "</div>" +
      '<div class="adm-modal" id="admModal"><div class="adm-modal__box">' +
        '<div class="adm-modal__head"><h3 id="admModalTitle">Edit</h3><button class="adm-x" id="admModalX">&times;</button></div>' +
        '<div class="adm-modal__body" id="admModalBody"></div>' +
        '<div class="adm-modal__foot"><button class="a-btn a-btn--ghost" id="admCancel">Cancel</button>' +
        '<button class="a-btn" id="admSave">Save</button></div>' +
      "</div></div>" +
      '<div class="adm-toast" id="admToast"></div>'
    );
  }

  function dashboard() {
    var d = state.data;
    var cards = [
      ["Members", d.people.filter(function (p) { return p.committee === "executive"; }).length],
      ["Notices", d.notices.length], ["News", d.news.length], ["Events", d.events.length],
      ["Gallery images", d.gallery.length]
    ];
    return '<div class="adm-note">Every section of the website is editable here. Press <b>Publish changes</b> after editing — the pages are rebuilt so all visitors see the update.</div>' +
      '<div class="adm-cards">' + cards.map(function (c) {
        return '<div class="adm-card"><b>' + c[1] + "</b><span>" + c[0] + "</span></div>";
      }).join("") + "</div>" +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Quick actions</h2></div>' +
      '<div style="padding:16px;display:flex;gap:10px;flex-wrap:wrap">' +
        ["accounts", "pages", "people", "notices", "news", "events", "gallery"].map(function (v) {
          return '<button class="a-btn a-btn--ghost" data-goto="' + v + '">' + (NAV.filter(function (n) { return n[0] === v; })[0] || ["", v])[1] + "</button>";
        }).join("") +
      "</div></div>";
  }

  /* ------------------------------------------------------------- accounts */
  function accData() {
    var d = state.data;
    d.accounts = d.accounts || { opening: 0, currency: "BDT", categories: [], transactions: [] };
    d.accounts.transactions = d.accounts.transactions || [];
    d.accounts.categories = d.accounts.categories || [];
    return d.accounts;
  }
  function num(v) { var n = parseFloat(v); return isNaN(n) ? 0 : n; }
  function money(v) { return num(v).toLocaleString("en-US", { maximumFractionDigits: 2 }); }

  function accountsView() {
    var a = accData(), cur = a.currency || "BDT";
    var all = a.transactions.slice().sort(function (x, y) {
      return String(y.date || "").localeCompare(String(x.date || ""));
    });
    var fMonth = state.accMonth || "all", fCat = state.accCat || "all",
        fMethod = state.accMethod || "all", q = (state.accQ || "").toLowerCase();

    function uniq(fn) {
      var o = {}, out = [];
      all.forEach(function (r) { var v = fn(r); if (v && !o[v]) { o[v] = 1; out.push(v); } });
      return out.sort();
    }
    var mkeys = uniq(function (r) { return String(r.date || "").slice(0, 7); }).reverse();
    var cats = uniq(function (r) { return r.category; });
    var methods = uniq(function (r) { return r.method; });

    var total = 0;
    all.forEach(function (r) { total += num(r.amount); });
    var opening = num(a.opening);

    var rows = all.filter(function (r) {
      if (fMonth !== "all" && String(r.date || "").slice(0, 7) !== fMonth) return false;
      if (fCat !== "all" && (r.category || "") !== fCat) return false;
      if (fMethod !== "all" && (r.method || "") !== fMethod) return false;
      if (q && (String(r.desc || "") + " " + String(r.ref || "") + " " + String(r.category || "")).toLowerCase().indexOf(q) === -1) return false;
      return true;
    });
    var fTotal = 0;
    rows.forEach(function (r) { fTotal += num(r.amount); });
    var balance = opening - total;

    var kpis = [
      ["Opening balance", money(opening) + " " + cur],
      ["Total expense", money(total) + " " + cur],
      ["Shown (filter)", money(fTotal) + " " + cur],
      ["Balance", money(balance) + " " + cur],
      ["Entries (filter)", String(rows.length)]
    ];

    var opts = function (list, sel) {
      return list.map(function (o) {
        return '<option value="' + esc(o[0]) + '"' + (sel === o[0] ? " selected" : "") + ">" + esc(o[1]) + "</option>";
      }).join("");
    };
    var sel = 'width:auto;min-width:130px;padding:7px 10px;border:1px solid #dfe6ea;border-radius:5px';

    var body = rows.length ? rows.map(function (r) {
      var idx = a.transactions.indexOf(r);
      return "<tr>" +
        "<td>" + esc(r.date || "") + "</td>" +
        "<td>" + esc(r.category || "-") + "</td>" +
        "<td>" + esc(r.desc || "") + "</td>" +
        "<td>" + esc(r.method || "") + "</td>" +
        "<td>" + esc(r.ref || "") + "</td>" +
        '<td style="text-align:right;font-weight:600;color:#b03a2e">-' + money(r.amount) + "</td>" +
        '<td><div class="row-actions">' +
          '<button class="a-btn a-btn--sm a-btn--ghost" data-aedit="' + idx + '">Edit</button>' +
          '<button class="a-btn a-btn--sm a-btn--danger" data-adel="' + idx + '">Delete</button>' +
        "</div></td></tr>";
    }).join("") : '<tr><td colspan="7" class="adm-empty">No expense matches this filter.</td></tr>';

    var activeFilter = (fMonth !== "all" || fCat !== "all" || fMethod !== "all" || q) ? 1 : 0;

    return '<div class="adm-note">Expense ledger for the association. Press <b>Publish changes</b> after editing.</div>' +
      '<div class="adm-cards">' + kpis.map(function (c) {
        return '<div class="adm-card"><b style="font-size:20px">' + esc(c[1]) + "</b><span>" + esc(c[0]) + "</span></div>";
      }).join("") + "</div>" +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Expenses (' + rows.length + ")</h2>" +
        '<div class="row-actions">' +
          '<button class="a-btn a-btn--ghost a-btn--sm" id="accExport">Export CSV</button>' +
          '<button class="a-btn a-btn--sm" id="accAdd">+ Add expense</button>' +
        "</div></div>" +
        '<div style="padding:14px 16px;display:flex;gap:10px;flex-wrap:wrap;align-items:center;border-bottom:1px solid #eef2f4">' +
          '<span style="display:flex;align-items:center;gap:8px">' +
            '<label style="font-size:12.5px;color:#6b7b83">Month</label>' +
            '<select id="accMonth" style="' + sel + '">' +
              opts([["all", "All months"]].concat(mkeys.map(function (m) { return [m, m]; })), fMonth) + "</select>" +
          "</span>" +
          '<span style="display:flex;align-items:center;gap:8px">' +
            '<label style="font-size:12.5px;color:#6b7b83">Category</label>' +
            '<select id="accCat" style="' + sel + '">' +
              opts([["all", "All categories"]].concat(cats.map(function (c) { return [c, c]; })), fCat) + "</select>" +
          "</span>" +
          '<span style="display:flex;align-items:center;gap:8px">' +
            '<label style="font-size:12.5px;color:#6b7b83">Paid by</label>' +
            '<select id="accMethod" style="' + sel + '">' +
              opts([["all", "All methods"]].concat(methods.map(function (m) { return [m, m]; })), fMethod) + "</select>" +
          "</span>" +
          '<input id="accQ" type="search" placeholder="Search description / voucher" value="' + esc(state.accQ || "") + '" style="flex:1;min-width:200px;padding:7px 10px;border:1px solid #dfe6ea;border-radius:5px">' +
          (activeFilter ? '<button class="a-btn a-btn--ghost a-btn--sm" id="accReset">Reset</button>' : "") +
          '<span style="margin-left:auto;display:flex;gap:8px;align-items:center">' +
            '<label style="font-size:12.5px;color:#6b7b83">Opening balance</label>' +
            '<input id="accOpening" type="number" step="0.01" value="' + esc(a.opening || 0) + '" style="width:110px;padding:7px 10px;border:1px solid #dfe6ea;border-radius:5px">' +
            '<button class="a-btn a-btn--ghost a-btn--sm" id="accOpeningSave">Save</button>' +
          "</span>" +
        "</div>" +
        '<table class="adm-table"><thead><tr><th>Date</th><th>Category</th><th>Description</th>' +
        '<th>Paid by</th><th>Voucher</th><th style="text-align:right">Amount</th><th style="text-align:right">Actions</th></tr></thead>' +
        "<tbody>" + body + "</tbody></table></div>";
  }

  function openAccountEditor(index) {
    var a = accData();
    var r = index === null
      ? { date: new Date().toISOString().slice(0, 10), category: "", desc: "", amount: "", method: "Cash", ref: "" }
      : a.transactions[index];
    var body =
      '<div class="grid2">' +
        '<div class="field"><label>Date</label><input type="date" data-af="date" value="' + esc(r.date || "") + '"></div>' +
        '<div class="field"><label>Amount (' + esc(a.currency || "BDT") + ')</label><input type="number" step="0.01" data-af="amount" value="' + esc(r.amount || "") + '"></div>' +
        '<div class="field"><label>Category — pick or type a new one</label>' +
          '<input type="text" list="accCats" data-af="category" value="' + esc(r.category || "") + '">' +
          '<datalist id="accCats">' + (a.categories || []).map(function (c) { return '<option value="' + esc(c) + '">'; }).join("") + "</datalist></div>" +
        '<div class="field"><label>Paid by</label><select data-af="method">' +
          ["Cash", "bKash", "Nagad", "Rocket", "Bank", "Cheque"].map(function (m) {
            return '<option value="' + m + '"' + (r.method === m ? " selected" : "") + ">" + m + "</option>";
          }).join("") + "</select></div>" +
        '<div class="field"><label>Voucher / reference no.</label><input type="text" data-af="ref" value="' + esc(r.ref || "") + '"></div>' +
      "</div>" +
      '<div class="field"><label>Description</label><input type="text" data-af="desc" value="' + esc(r.desc || "") + '"></div>';

    showModal((index === null ? "Add" : "Edit") + " expense", body, function () {
      var out = {};
      document.querySelectorAll("#admModalBody [data-af]").forEach(function (el) { out[el.dataset.af] = el.value.trim(); });
      if (!out.date) { alert("Please choose a date."); return; }
      if (!out.amount || num(out.amount) <= 0) { alert("Please enter an amount greater than zero."); return; }
      out.amount = num(out.amount);
      out.type = "expense";
      if (out.category && (a.categories || []).indexOf(out.category) === -1) {
        a.categories.push(out.category);
      }
      if (index === null) a.transactions.push(out); else a.transactions[index] = out;
      closeModal(); renderApp();
      toast("Expense saved — press Publish changes.");
    });
  }

  function settingsView() {
    var s = state.data.settings;
    var fields = [["name", "Association name"], ["name_bn", "Name (Bangla)"], ["established", "Established"],
                  ["address", "Address"], ["phone", "Phone"], ["tel", "Telephone (landline)"],
                  ["email", "E-mail"], ["website", "Website"],
                  ["hours", "Office hours"], ["year", "Copyright year"]];
    var counterRows = state.data.counters.map(function (c, i) {
      return '<div class="grid2" style="grid-template-columns:2fr 1fr;gap:10px;margin-bottom:8px">' +
        '<input type="text" data-counter="' + i + '" data-f="label" value="' + esc(c.label) + '">' +
        '<input type="text" data-counter="' + i + '" data-f="value" value="' + esc(c.value) + '"></div>';
    }).join("");
    return '<div class="adm-panel"><div class="adm-panel__head"><h2>Site settings</h2>' +
      '<button class="a-btn" id="saveSettings">Save settings</button></div><div style="padding:18px">' +
      '<div class="grid2">' + fields.map(function (f) {
        return '<div class="field"><label>' + f[1] + '</label><input type="text" data-s="' + f[0] + '" value="' + esc(s[f[0]] || "") + '"></div>';
      }).join("") + "</div>" +
      '<div class="field"><label>Footer “About” text</label><textarea rows="3" data-s="footer_about">' + esc(s.footer_about || "") + '</textarea></div>' +
      '<div class="field"><label>Ticker text (Exclusive bar)</label><input type="text" data-s="eyebrow" value="' + esc(state.data.eyebrow || "") + '"></div>' +
      "</div></div>" +
      '<div class="adm-panel" style="margin-top:18px"><div class="adm-panel__head"><h2>Home page counters</h2>' +
      '<button class="a-btn a-btn--sm" id="saveCounters">Save counters</button></div><div style="padding:18px">' +
      '<div style="display:grid;grid-template-columns:2fr 1fr;gap:10px;font-size:12px;color:#7b8b93;margin-bottom:6px"><span>Label</span><span>Value</span></div>' +
      counterRows + "</div></div>";
  }

  function cecMessageView() {
    var m = state.data.cec_message || {};
    return '<div class="adm-note">The message shown on the CEC Message page (Election menu).</div>' +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>CEC Message</h2>' +
      '<button class="a-btn" id="saveCec">Save message</button></div><div style="padding:18px">' +
      '<div class="grid2">' +
        '<div class="field"><label>Name</label><input type="text" data-cec="name" value="' + esc(m.name || "") + '"></div>' +
        '<div class="field"><label>Designation</label><input type="text" data-cec="role" value="' + esc(m.role || "") + '"></div>' +
        '<div class="field"><label>Photo (assets/img/people/…)</label><input type="text" data-cec="photo" value="' + esc(m.photo || "") + '"></div>' +
      '</div>' +
      '<div class="field"><label>Message (HTML allowed)</label><textarea rows="10" data-cec="body">' + esc(m.body || "") + '</textarea></div>' +
      '</div></div>';
  }

  function pagesView() {
    var pages = state.data.pages;
    var order = ["about", "history", "mission", "constitution", "activities", "library",
                 "finance-department", "cultural-department", "sports-department"];
    return '<div class="adm-note">These are the text pages (About, History, Mission, departments…). Content accepts simple HTML — &lt;p&gt;, &lt;h2&gt;, &lt;ul&gt;.</div>' +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Pages</h2></div>' +
      '<table class="adm-table"><thead><tr><th>Page</th><th>Heading</th><th style="text-align:right">Action</th></tr></thead><tbody>' +
      order.map(function (k) {
        var p = pages[k] || { title: k, body: "" };
        return "<tr><td>" + esc(k) + "</td><td>" + esc(p.title || "") + "</td>" +
          '<td><div class="row-actions"><button class="a-btn a-btn--sm a-btn--ghost" data-page="' + k + '">Edit</button></div></td></tr>';
      }).join("") + "</tbody></table></div>";
  }

  function tableView(key) {
    var conf = TABLE[key];
    var rows = state.data[conf.key] = state.data[conf.key] || [];
    if (key === "people") {
      rows = rows.filter(function (p) { return p.committee === state.peopleFilter; });
    }
    var head = conf.cols.map(function (c) { return "<th>" + c[1] + "</th>"; }).join("") +
      '<th style="text-align:right">Actions</th>';
    var body = rows.length ? rows.map(function (r) {
      var idx = state.data[conf.key].indexOf(r);
      var cells = conf.cols.map(function (c) {
        if (key === "people" && c[0] === "name") {
          return '<td><img src="assets/img/people/' + esc(r.photo || "p01.jpg") + '" alt=""> ' + esc(r[c[0]]) + "</td>";
        }
        return "<td>" + esc(r[c[0]]) + "</td>";
      }).join("");
      return "<tr>" + cells + '<td><div class="row-actions">' +
        '<button class="a-btn a-btn--sm a-btn--ghost" data-edit="' + idx + '">Edit</button>' +
        '<button class="a-btn a-btn--sm a-btn--danger" data-del="' + idx + '">Delete</button>' +
        "</div></td></tr>";
    }).join("") : '<tr><td colspan="' + (conf.cols.length + 1) + '" class="adm-empty">No records yet</td></tr>';

    var filterBar = key === "people"
      ? '<div style="padding:12px 16px;border-bottom:1px solid #eef2f4;display:flex;gap:8px">' +
        [["executive", "Executive Committee"], ["ex", "Ex Executive"], ["sub", "Sub Committee"]].map(function (f) {
          return '<button class="a-btn a-btn--sm ' + (state.peopleFilter === f[0] ? "" : "a-btn--ghost") +
            '" data-filter="' + f[0] + '">' + f[1] + "</button>";
        }).join("") + "</div>"
      : "";

    return '<div class="adm-panel"><div class="adm-panel__head"><h2>' + conf.title + " (" + rows.length + ")</h2>" +
      '<button class="a-btn" data-add>+ Add new</button></div>' + filterBar +
      '<table class="adm-table"><thead><tr>' + head + "</tr></thead><tbody>" + body + "</tbody></table></div>";
  }


  /* ---------------------------------------------------------- image upload */
  function uploadImage(file, cb) {
    var reader = new FileReader();
    reader.onload = function () {
      fetch("/api/upload", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: file.name, data: reader.result })
      }).then(function (r) { return r.json(); }).then(function (res) {
        if (!res.ok) { toast("Upload failed: " + (res.error || "unknown")); return; }
        cb(res.path);
        toast("Image uploaded: " + res.path);
      }).catch(function (e) { toast("Upload failed"); });
    };
    reader.readAsDataURL(file);
  }

  function wireUploadField(input) {
    if (!input || input.dataset.uploadWired) return;
    input.dataset.uploadWired = "1";
    var wrap = document.createElement("div");
    wrap.style.cssText = "display:flex;gap:8px;align-items:center;margin-top:6px";
    var btn = document.createElement("button");
    btn.type = "button"; btn.className = "a-btn a-btn--sm a-btn--ghost"; btn.textContent = "⬆ Upload image";
    var file = document.createElement("input");
    file.type = "file"; file.accept = "image/*"; file.style.display = "none";
    var prev = document.createElement("img");
    prev.style.cssText = "width:42px;height:42px;object-fit:cover;border:1px solid #dfe6ea;border-radius:4px;display:none";
    var src = input.value ? (input.value.indexOf("assets/") === 0 ? input.value : "assets/img/" + (input.dataset.fkind === "people" ? "people/" : "") + input.value) : "";
    if (src) { prev.src = src; prev.style.display = "block"; }
    btn.addEventListener("click", function () { file.click(); });
    file.addEventListener("change", function () {
      if (!file.files || !file.files[0]) return;
      uploadImage(file.files[0], function (path) {
        input.value = path;
        prev.src = "assets/img/" + path;
        prev.style.display = "block";
        input.dispatchEvent(new Event("input", { bubbles: true }));
      });
    });
    wrap.appendChild(btn); wrap.appendChild(file); wrap.appendChild(prev);
    input.parentNode.appendChild(wrap);
  }

  function galleryView() {
    var imgs = state.data.gallery;
    return '<div class="adm-note">Images are served from <code>assets/img/</code>. Add the file name (e.g. <code>slide-4.jpg</code>) — upload a new file to that folder to use it.</div>' +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Photo gallery (' + imgs.length + ")</h2>" +
      '<div class="row-actions"><button class="a-btn a-btn--ghost" id="uploadImages">⬆ Upload images</button>' +
      '<button class="a-btn" id="addImage">+ Add image</button></div></div><div style="padding:18px">' +
      '<input type="file" id="galleryFiles" accept="image/*" multiple style="display:none">' +
      '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:14px">' +
      imgs.map(function (im, i) {
        return '<figure style="margin:0;border:1px solid #e3e8ec;border-radius:6px;overflow:hidden">' +
          '<img src="assets/img/' + esc(im) + '" style="width:100%;height:100px;object-fit:cover;display:block">' +
          '<figcaption style="padding:8px;font-size:12px;color:#5b6b74;display:flex;justify-content:space-between;gap:6px;align-items:center">' +
          '<span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(im) + "</span>" +
          '<button class="a-btn a-btn--sm a-btn--danger" data-imgdel="' + i + '">×</button></figcaption></figure>';
      }).join("") + "</div></div></div>";
  }

  function linksView() {
    return tableView("links") + '<div style="height:18px"></div>' + tableView("forms");
  }

  function disciplinesView() {
    var list = state.data.disciplines || [];
    return '<div class="adm-note">The Discipline Committee links shown on the home page. Add, rename or remove any row.</div>' +
      '<div class="adm-panel"><div class="adm-panel__head"><h2>Discipline committee (' + list.length + ')</h2>' +
      '<div class="row-actions"><button class="a-btn a-btn--ghost a-btn--sm" id="addDiscipline">+ Add</button>' +
      '<button class="a-btn a-btn--sm" id="saveDisciplines">Save list</button></div></div><div style="padding:18px">' +
      (list.length ? list.map(function (d, i) {
        return '<div style="display:flex;gap:8px;margin-bottom:8px;align-items:center">' +
          '<input type="text" data-disc="' + i + '" value="' + esc(d) + '" style="flex:1;padding:8px;border:1px solid #dfe6ea;border-radius:5px">' +
          '<button class="a-btn a-btn--sm a-btn--danger" data-discdel="' + i + '">Delete</button></div>';
      }).join("") : '<p class="adm-empty">No items</p>') + "</div></div>";
  }

  function speechesView() {
    var sp = state.data.speeches || {};
    function block(k, label) {
      var it = sp[k] || {};
      return '<div class="adm-panel" style="margin-bottom:18px"><div class="adm-panel__head"><h2>' + label + '</h2></div>' +
        '<div style="padding:18px">' +
        '<div class="field"><label>Section heading</label><input type="text" data-sp="' + k + '" data-f="heading" value="' + esc(it.heading || "") + '"></div>' +
        '<div class="field"><label>Short line (home page card)</label><input type="text" data-sp="' + k + '" data-f="lead" value="' + esc(it.lead || "") + '"></div>' +
        '<div class="field"><label>Full message (HTML allowed)</label><textarea rows="8" data-sp="' + k + '" data-f="body">' + esc(it.body || "") + "</textarea></div>" +
        "</div></div>";
    }
    return '<div class="adm-note">Shown on the home page cards and on the President / Secretary speech pages.</div>' +
      block("president", "President") + block("secretary", "General Secretary") +
      '<button class="a-btn" id="saveSpeeches">Save speeches</button>';
  }

  function paymentView() {
    var p = state.data.payment || {}, so = state.data.social || {};
    return '<div class="adm-panel"><div class="adm-panel__head"><h2>Footer payment &amp; social links</h2>' +
      '<button class="a-btn" id="savePayment">Save</button></div><div style="padding:18px">' +
      '<div class="field"><label>Payment note (footer)</label><textarea rows="3" data-pay="note">' + esc(p.note || "") + "</textarea></div>" +
      '<div class="field"><label>Payment methods (comma separated)</label><input type="text" data-pay="methods" value="' + esc((p.methods || []).join(", ")) + '"></div>' +
      '<div class="grid2">' +
      '<div class="field"><label>Facebook URL</label><input type="text" data-soc="facebook" value="' + esc(so.facebook || "") + '"></div>' +
      '<div class="field"><label>YouTube URL</label><input type="text" data-soc="youtube" value="' + esc(so.youtube || "") + '"></div>' +
      '<div class="field"><label>LinkedIn URL</label><input type="text" data-soc="linkedin" value="' + esc(so.linkedin || "") + '"></div>' +
      "</div></div></div>";
  }

  /* --------------------------------------------------------------- render */
  function renderApp() {
    if (!sessionStorage.getItem(AUTH)) { loginView(); return; }
    document.body.classList.add("admin-body");
    var heading = "Dashboard", content = "";
    if (state.view === "dashboard") content = dashboard();
    else if (state.view === "accounts") { heading = "Accounts"; content = accountsView(); }
    else if (state.view === "cec_message") { heading = "CEC Message"; content = cecMessageView(); }
    else if (state.view === "settings") { heading = "Site Settings"; content = settingsView(); }
    else if (state.view === "pages") { heading = "Pages"; content = pagesView(); }
    else if (state.view === "gallery") { heading = "Gallery"; content = galleryView(); }
    else if (state.view === "links") { heading = "Links & Forms"; content = linksView(); }
    else if (state.view === "disciplines") { heading = "Discipline Committee"; content = disciplinesView(); }
    else if (state.view === "speeches") { heading = "Speeches"; content = speechesView(); }
    else if (state.view === "payment") { heading = "Footer & Social"; content = paymentView(); }
    else if (TABLE[state.view]) { heading = TABLE[state.view].title; content = tableView(state.view); }
    app.innerHTML = shell(content, heading);
    bind();
    translateDom(app);
  }

  /* --------------------------------------------------------------- events */
  function bind() {
    app.querySelectorAll("[data-view]").forEach(function (a) {
      a.addEventListener("click", function (e) { e.preventDefault(); state.view = a.dataset.view; renderApp(); });
    });
    app.querySelectorAll("[data-goto]").forEach(function (b) {
      b.addEventListener("click", function () { state.view = b.dataset.goto; renderApp(); });
    });
    app.querySelectorAll("[data-filter]").forEach(function (b) {
      b.addEventListener("click", function () { state.peopleFilter = b.dataset.filter; renderApp(); });
    });
    var lo = document.getElementById("admLogout");
    if (lo) lo.addEventListener("click", function () { sessionStorage.removeItem(AUTH); renderApp(); });

    var lg = document.getElementById("admLang");
    if (lg) lg.addEventListener("click", function () {
      state.lang = state.lang === "bn" ? "en" : "bn";
      try { localStorage.setItem(LANG_KEY, state.lang); } catch (e) {}
      renderApp();
    });

    var pub = document.getElementById("admPublish");
    if (pub) pub.addEventListener("click", publish);

    var upImgs = document.getElementById("uploadImages");
    var gFiles = document.getElementById("galleryFiles");
    if (upImgs && gFiles) {
      upImgs.addEventListener("click", function () { gFiles.click(); });
      gFiles.addEventListener("change", function () {
        var files = Array.prototype.slice.call(gFiles.files || []);
        if (!files.length) return;
        var left = files.length;
        files.forEach(function (f) {
          uploadImage(f, function (path) {
            state.data.gallery.push(path);
            if (--left === 0) { renderApp(); toast("Images added — press Publish changes."); }
          });
        });
      });
    }

    var add = app.querySelector("[data-add]");
    if (add) add.addEventListener("click", function () { openEditor(null); });
    app.querySelectorAll("[data-edit]").forEach(function (b) {
      b.addEventListener("click", function () { openEditor(Number(b.dataset.edit)); });
    });
    app.querySelectorAll("[data-del]").forEach(function (b) {
      b.addEventListener("click", function () {
        var arr = state.data[TABLE[state.view].key];
        var rec = arr[Number(b.dataset.del)];
        if (!confirm("Delete “" + (rec.name || rec.title) + "”?")) return;
        arr.splice(Number(b.dataset.del), 1);
        renderApp();
        toast("Deleted — press Publish changes to apply.");
      });
    });
    app.querySelectorAll("[data-page]").forEach(function (b) {
      b.addEventListener("click", function () { openPageEditor(b.dataset.page); });
    });

    var ss = document.getElementById("saveSettings");
    if (ss) ss.addEventListener("click", function () {
      document.querySelectorAll("[data-s]").forEach(function (el) {
        state.data.settings[el.dataset.s] = el.value.trim();
      });
      state.data.eyebrow = document.querySelector('[data-s="eyebrow"]').value.trim();
      toast("Settings saved locally — press Publish changes.");
    });
    var sc = document.getElementById("saveCounters");
    if (sc) sc.addEventListener("click", function () {
      document.querySelectorAll("[data-counter]").forEach(function (el) {
        var i = Number(el.dataset.counter);
        state.data.counters[i] = state.data.counters[i] || {};
        state.data.counters[i][el.dataset.f] = el.value.trim();
      });
      toast("Counters saved locally — press Publish changes.");
    });
    var accAdd = document.getElementById("accAdd");
    if (accAdd) accAdd.addEventListener("click", function () { openAccountEditor(null); });
    app.querySelectorAll("[data-aedit]").forEach(function (b) {
      b.addEventListener("click", function () { openAccountEditor(Number(b.dataset.aedit)); });
    });
    app.querySelectorAll("[data-adel]").forEach(function (b) {
      b.addEventListener("click", function () {
        var a = accData();
        var r = a.transactions[Number(b.dataset.adel)];
        if (!confirm("Delete this expense (" + (r.desc || r.category || "entry") + ")?")) return;
        a.transactions.splice(Number(b.dataset.adel), 1);
        renderApp();
        toast("Deleted — press Publish changes to apply.");
      });
    });
    var am = document.getElementById("accMonth");
    if (am) am.addEventListener("change", function () { state.accMonth = am.value; renderApp(); });
    var ac = document.getElementById("accCat");
    if (ac) ac.addEventListener("change", function () { state.accCat = ac.value; renderApp(); });
    var ame = document.getElementById("accMethod");
    if (ame) ame.addEventListener("change", function () { state.accMethod = ame.value; renderApp(); });
    var aq = document.getElementById("accQ");
    if (aq) {
      aq.addEventListener("input", function () {
        state.accQ = aq.value;
        state.refocusQ = true;
        renderApp();
      });
      if (state.refocusQ) {
        aq.focus();
        aq.setSelectionRange(aq.value.length, aq.value.length);
        state.refocusQ = false;
      }
    }
    var ar = document.getElementById("accReset");
    if (ar) ar.addEventListener("click", function () {
      state.accMonth = "all"; state.accCat = "all"; state.accMethod = "all"; state.accQ = "";
      renderApp();
    });
    var ao = document.getElementById("accOpeningSave");
    if (ao) ao.addEventListener("click", function () {
      accData().opening = num(document.getElementById("accOpening").value);
      renderApp();
      toast("Opening balance saved — press Publish changes.");
    });
    var ax = document.getElementById("accExport");
    if (ax) ax.addEventListener("click", function () {
      var a = accData();
      var fMonth = state.accMonth || "all", fCat = state.accCat || "all",
          fMethod = state.accMethod || "all", q = (state.accQ || "").toLowerCase();
      var rows = a.transactions.filter(function (r) {
        if (fMonth !== "all" && String(r.date || "").slice(0, 7) !== fMonth) return false;
        if (fCat !== "all" && (r.category || "") !== fCat) return false;
        if (fMethod !== "all" && (r.method || "") !== fMethod) return false;
        if (q && (String(r.desc || "") + " " + String(r.ref || "") + " " + String(r.category || "")).toLowerCase().indexOf(q) === -1) return false;
        return true;
      });
      var csv = "Date,Category,Description,Paid by,Voucher,Amount\n" + rows.map(function (r) {
        return [r.date, r.category, r.desc, r.method, r.ref, r.amount].map(function (v) {
          return '"' + String(v == null ? "" : v).replace(/"/g, '""') + '"';
        }).join(",");
      }).join("\n");
      var blob = new Blob([csv], { type: "text/csv;charset=utf-8" });
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      link.href = url; link.download = "expenses.csv";
      document.body.appendChild(link); link.click(); link.remove();
      URL.revokeObjectURL(url);
      toast("CSV exported (" + rows.length + " rows).");
    });

    var saveCec = document.getElementById("saveCec");
    if (saveCec) saveCec.addEventListener("click", function () {
      var m = state.data.cec_message = state.data.cec_message || {};
      app.querySelectorAll("[data-cec]").forEach(function (el) { m[el.dataset.cec] = el.value; });
      renderApp();
      toast("CEC message saved — press Publish changes.");
    });

    var ad = document.getElementById("addDiscipline");
    if (ad) ad.addEventListener("click", function () {
      state.data.disciplines = state.data.disciplines || [];
      state.data.disciplines.push("New discipline committee");
      renderApp();
    });
    app.querySelectorAll("[data-discdel]").forEach(function (b) {
      b.addEventListener("click", function () {
        state.data.disciplines.splice(Number(b.dataset.discdel), 1);
        renderApp();
      });
    });
    var sd = document.getElementById("saveDisciplines");
    if (sd) sd.addEventListener("click", function () {
      var out = [];
      app.querySelectorAll("[data-disc]").forEach(function (el) { out.push(el.value.trim()); });
      state.data.disciplines = out;
      toast("Discipline list saved — press Publish changes.");
    });
    var ssp = document.getElementById("saveSpeeches");
    if (ssp) ssp.addEventListener("click", function () {
      state.data.speeches = state.data.speeches || {};
      app.querySelectorAll("[data-sp]").forEach(function (el) {
        var k = el.dataset.sp;
        state.data.speeches[k] = state.data.speeches[k] || {};
        state.data.speeches[k][el.dataset.f] = el.value;
      });
      toast("Speeches saved — press Publish changes.");
    });
    var pay = document.getElementById("savePayment");
    if (pay) pay.addEventListener("click", function () {
      state.data.payment = state.data.payment || {};
      state.data.social = state.data.social || {};
      app.querySelectorAll("[data-pay]").forEach(function (el) {
        if (el.dataset.pay === "methods") {
          state.data.payment.methods = el.value.split(",").map(function (x) { return x.trim(); }).filter(Boolean);
        } else {
          state.data.payment[el.dataset.pay] = el.value;
        }
      });
      app.querySelectorAll("[data-soc]").forEach(function (el) {
        state.data.social[el.dataset.soc] = el.value.trim();
      });
      toast("Footer & social saved — press Publish changes.");
    });
    var ai = document.getElementById("addImage");
    if (ai) ai.addEventListener("click", function () {
      var name = prompt("Image file name in assets/img/", "news-1.jpg");
      if (!name) return;
      state.data.gallery.push(name.trim());
      renderApp();
      toast("Added — press Publish changes.");
    });
    app.querySelectorAll("[data-imgdel]").forEach(function (b) {
      b.addEventListener("click", function () {
        state.data.gallery.splice(Number(b.dataset.imgdel), 1);
        renderApp();
        toast("Removed — press Publish changes.");
      });
    });
  }

  /* ---------------------------------------------------------------- modal */
  function openEditor(index) {
    var conf = TABLE[state.view];
    var arr = state.data[conf.key];
    var rec = index === null ? {} : arr[index];
    var body = conf.fields.map(function (f) {
      var val = rec[f[0]] == null ? "" : rec[f[0]];
      if (f[2] === "textarea") {
        return '<div class="field"><label>' + f[1] + '</label><textarea rows="3" data-f="' + f[0] + '">' + esc(val) + "</textarea></div>";
      }
      if (Array.isArray(f[2])) {
        return '<div class="field"><label>' + f[1] + '</label><select data-f="' + f[0] + '">' +
          f[2].map(function (o) {
            return '<option value="' + o + '"' + (val === o ? " selected" : "") + ">" +
              ({ executive: "Executive Committee", ex: "Ex Executive Committee", sub: "Sub Committee" }[o] || o) + "</option>";
          }).join("") + "</select></div>";
      }
      return '<div class="field"><label>' + f[1] + '</label><input type="text" data-f="' + f[0] + '" value="' + esc(val) + '"></div>';
    }).join("");
    showModal((index === null ? "Add" : "Edit") + " — " + conf.title, '<div class="grid2">' + body + "</div>", function () {
      var out = {};
      document.querySelectorAll("#admModalBody [data-f]").forEach(function (el) { out[el.dataset.f] = el.value.trim(); });
      if (!out.name && !out.title) { alert("Please fill the name/title."); return; }
      if (conf.key === "people" && !out.committee) out.committee = state.peopleFilter;
      if (index === null) arr.push(out); else arr[index] = out;
      closeModal(); renderApp();
      toast("Saved — press Publish changes to apply.");
    });
    var mb = document.getElementById("admModalBody");
    if (mb) {
      mb.querySelectorAll("input[data-f]").forEach(function (inp) {
        var k = (inp.dataset.f || "").toLowerCase();
        if (k === "photo" || k === "img" || k === "thumb") {
          inp.dataset.fkind = "people";
          wireUploadField(inp);
        }
      });
    }
  }

  function openPageEditor(key) {
    var p = state.data.pages[key] || { title: key, body: "" };
    var body =
      '<div class="field"><label>Page heading</label><input type="text" id="pgTitle" value="' + esc(p.title) + '"></div>' +
      '<div class="field"><label>Body (HTML allowed)</label><textarea id="pgBody" rows="16" style="font-family:ui-monospace,Menlo,monospace;font-size:13px">' + esc(p.body) + "</textarea></div>";
    showModal("Edit page — " + key, body, function () {
      state.data.pages[key] = {
        title: document.getElementById("pgTitle").value.trim(),
        body: document.getElementById("pgBody").value
      };
      closeModal(); renderApp();
      toast("Page saved — press Publish changes.");
    });
  }

  function showModal(title, body, onSave) {
    document.getElementById("admModalTitle").textContent = title;
    document.getElementById("admModalBody").innerHTML = body;
    document.getElementById("admModal").classList.add("is-open");
    document.getElementById("admSave").onclick = onSave;
  }
  function closeModal() { document.getElementById("admModal").classList.remove("is-open"); }
  document.addEventListener("click", function (e) {
    if (e.target && ["admCancel", "admModalX", "admModal"].indexOf(e.target.id) > -1) closeModal();
  });

  /* -------------------------------------------------------------- publish */
  function exportJSON() {
    var blob = new Blob([JSON.stringify(state.data, null, 1)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "content.json";
    a.click();
    URL.revokeObjectURL(a.href);
    toast("content.json downloaded — replace data/content.json in your repo.");
  }

  function publish() {
    if (state.static) {
      exportJSON();
      return;
    }
    var btn = document.getElementById("admPublish");
    if (btn) { btn.disabled = true; btn.textContent = "Publishing…"; }
    api("/api/save", state.data).then(function (r) {
      if (r && r.ok) {
        toast("Published — all pages rebuilt.");
      } else {
        toast("Publish failed: " + ((r && r.error) || "server error"), false);
      }
    }).catch(function () {
      toast("Publish failed — server not reachable.", false);
    }).then(function () {
      if (btn) { btn.disabled = false; btn.textContent = "Publish changes"; }
    });
  }

  /* ----------------------------------------------------------------- boot */
  function boot() {
    api("/api/content").then(function (d) {
      state.data = d && d.settings ? d : (window.CONTENT || {});
      state.static = !(d && d.settings);
      renderApp();
    }).catch(function () {
      state.data = window.CONTENT || {};
      state.static = true;
      renderApp();
    });
  }
  boot();
})();
