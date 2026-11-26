/* Лабораторная №13. Вариант 8 (средний). Система заказов. Структура: очередь FIFO. */
class OrderSystem {
  constructor() { this.queue = []; }                     // push — в конец, shift — с начала

  add(number, description) {
    if (this.find(number) !== null) return false;        // дубликат номера
    this.queue.push({ number, description });
    return true;
  }
  serveNext() { return this.queue.length ? this.queue.shift() : null; }
  find(number) { return this.queue.find(o => o.number === number) || null; }
  report() { return { count: this.queue.length, numbers: this.queue.map(o => o.number) }; }
}

const $ = id => document.getElementById(id);
function say(id, text, ok) {
  const el = $(id);
  el.textContent = text;
  el.className = "msg " + (ok ? "ok" : "err");
}

const orders = new OrderSystem();

function renderOrders() {
  const list = $("od-list");
  list.innerHTML = "";
  orders.queue.forEach(o => {
    const li = document.createElement("li");
    li.textContent = `№${o.number} — ${o.description}`;
    list.appendChild(li);
  });
  const r = orders.report();
  $("od-report").textContent = r.count
    ? `Осталось заказов: ${r.count} (номера: ${r.numbers.join(", ")})`
    : "Очередь пуста";
}

$("od-add").onclick = () => {
  const num = parseInt($("od-num").value, 10);
  const desc = $("od-desc").value.trim();
  if (Number.isNaN(num) || !desc) return say("od-msg", "Введите номер и описание", false);
  const ok = orders.add(num, desc);
  say("od-msg", ok ? "Заказ принят" : "Заказ с таким номером уже есть", ok);
  renderOrders();
};
$("od-serve").onclick = () => {
  const o = orders.serveNext();
  say("od-msg", o ? `Выдан заказ №${o.number}: ${o.description}` : "Очередь пуста", !!o);
  renderOrders();
};
$("od-find").onclick = () => {
  const num = parseInt($("od-num").value, 10);
  if (Number.isNaN(num)) return say("od-msg", "Введите номер заказа", false);
  const o = orders.find(num);
  say("od-msg", o ? `Найден: №${o.number} — ${o.description}` : "Заказ не найден", !!o);
};

// ---------- ТЕСТЫ ----------
const show = v => JSON.stringify(v);

function runTests() {
  const rows = [];
  const check = (title, expected, actual) =>
    rows.push({ title, expected: show(expected), actual: show(actual),
                ok: show(expected) === show(actual) });

  const s = new OrderSystem();
  s.add(1, "Пицца"); s.add(2, "Суши"); s.add(3, "Салат");
  check("1. Выдаётся первый добавленный (FIFO)", { number: 1, description: "Пицца" }, s.serveNext());
  check("2. Выдача из пустой очереди", null, new OrderSystem().serveNext());
  check("3. Заказ с повторным номером", false, s.add(2, "Другое"));
  check("4. Поиск несуществующего номера", null, s.find(99));
  check("4. Поиск существующего номера", { number: 3, description: "Салат" }, s.find(3));
  check("5. Отчёт об оставшихся", { count: 2, numbers: [2, 3] }, s.report());
  s.serveNext(); s.serveNext();
  check("5. Отчёт после опустошения", { count: 0, numbers: [] }, s.report());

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
renderOrders();
