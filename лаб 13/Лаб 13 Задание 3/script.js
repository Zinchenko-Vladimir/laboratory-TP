/* Лабораторная №13. Вариант 17 (повышенный). История браузера. Структура: два стека. */
class BrowserHistory {
  constructor() {
    this.current = null;
    this.backStack = [];
    this.forwardStack = [];
  }
  visit(url) {
    if (!url || url === this.current) return false;
    if (this.current !== null) this.backStack.push(this.current);
    this.current = url;
    this.forwardStack = [];                              // очистка forward при новом переходе
    return true;
  }
  back() {
    if (!this.backStack.length) return null;
    this.forwardStack.push(this.current);
    this.current = this.backStack.pop();
    return this.current;
  }
  forward() {
    if (!this.forwardStack.length) return null;
    this.backStack.push(this.current);
    this.current = this.forwardStack.pop();
    return this.current;
  }
  state() {
    return {
      back: [...this.backStack],
      current: this.current,
      forward: [...this.forwardStack].reverse()
    };
  }
}

const $ = id => document.getElementById(id);
function say(id, text, ok) {
  const el = $(id);
  el.textContent = text;
  el.className = "msg " + (ok ? "ok" : "err");
}

const browser = new BrowserHistory();

function fillList(id, items) {
  const ul = $(id);
  ul.innerHTML = "";
  items.forEach(t => {
    const li = document.createElement("li");
    li.textContent = t;
    ul.appendChild(li);
  });
}

function renderBrowser() {
  const s = browser.state();
  fillList("br-back-list", [...s.back].reverse());      // вершина стека сверху
  fillList("br-forward-list", s.forward);
  $("br-current").textContent = s.current === null ? "—" : s.current;
}

$("br-go").onclick = () => {
  const ok = browser.visit($("br-url").value.trim());
  say("br-msg", ok ? "Переход выполнен, forward очищен" : "Пустой URL или вы уже на этой странице", ok);
  if (ok) $("br-url").value = "";
  renderBrowser();
};
$("br-back").onclick = () => {
  const p = browser.back();
  say("br-msg", p !== null ? `Назад: ${p}` : "Назад идти некуда", p !== null);
  renderBrowser();
};
$("br-forward").onclick = () => {
  const p = browser.forward();
  say("br-msg", p !== null ? `Вперёд: ${p}` : "Вперёд идти некуда", p !== null);
  renderBrowser();
};

// ---------- ТЕСТЫ ----------
const show = v => JSON.stringify(v);

function runTests() {
  const rows = [];
  const check = (title, expected, actual) =>
    rows.push({ title, expected: show(expected), actual: show(actual),
                ok: show(expected) === show(actual) });

  const b = new BrowserHistory();
  b.visit("a.com"); b.visit("b.com"); b.visit("c.com");
  check("1. Назад → b.com", "b.com", b.back());
  check("1. Вперёд → c.com", "c.com", b.forward());
  const e = new BrowserHistory();
  check("2. Назад/вперёд на пустой истории", [null, null], [e.back(), e.forward()]);
  check("3. Переход на текущую страницу", false, b.visit("c.com"));
  check("4. Вперёд, когда истории вперёд нет", null, b.forward());
  check("4. Пустой URL", false, b.visit(""));
  b.back(); b.back(); b.visit("d.com");
  check("5. После нового перехода forward очищен",
        { back: ["a.com"], current: "d.com", forward: [] }, b.state());
  check("5. Вперёд после очистки невозможен", null, b.forward());

  const tbody = $("test-table");
  tbody.innerHTML = "";
  rows.forEach(r => {
    const tr = document.createElement("tr");
    [r.title, r.expected, r.actual].forEach(t => {
      const td = document.createElement("td");
      td.textContent = t;
      tr.appendChild(td);
    });
    const res = document.createElement("td");
    res.textContent = r.ok ? "OK" : "ОШИБКА";
    res.className = r.ok ? "pass" : "fail";
    tr.appendChild(res);
    tbody.appendChild(tr);
  });
  const passed = rows.filter(r => r.ok).length;
  say("test-summary", `Пройдено ${passed} из ${rows.length} проверок`, passed === rows.length);
}

$("run-tests").onclick = runTests;
renderBrowser();
