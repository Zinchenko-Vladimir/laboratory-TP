/* Лабораторная №13. Вариант 6 (базовый). Телефонная книга. Структура: Map. */
class PhoneBook {
  constructor() { this.contacts = new Map(); }           // имя -> телефон

  add(name, phone) {
    if (this.contacts.has(name)) return false;           // дубликат
    this.contacts.set(name, phone);
    return true;
  }
  find(name) { return this.contacts.has(name) ? this.contacts.get(name) : null; }
  update(name, phone) {
    if (!this.contacts.has(name)) return false;
    this.contacts.set(name, phone);
    return true;
  }
  delete(name) { return this.contacts.delete(name); }
}

const $ = id => document.getElementById(id);
function say(id, text, ok) {
  const el = $(id);
  el.textContent = text;
  el.className = "msg " + (ok ? "ok" : "err");
}

const book = new PhoneBook();

function renderBook() {
  const tbody = $("pb-table");
  tbody.innerHTML = "";
  if (!book.contacts.size) {
    tbody.innerHTML = '<tr><td colspan="2">Телефонная книга пуста</td></tr>';
    return;
  }
  for (const [name, phone] of book.contacts) {
    const tr = document.createElement("tr");
    const tdName = document.createElement("td");
    const tdPhone = document.createElement("td");
    tdName.textContent = name;
    tdPhone.textContent = phone;
    tr.append(tdName, tdPhone);
    tbody.appendChild(tr);
  }
}

const pbName = () => $("pb-name").value.trim();
const pbPhone = () => $("pb-phone").value.trim();

$("pb-add").onclick = () => {
  if (!pbName() || !pbPhone()) return say("pb-msg", "Введите имя и телефон", false);
  const ok = book.add(pbName(), pbPhone());
  say("pb-msg", ok ? "Контакт добавлен" : "Такой контакт уже есть", ok);
  renderBook();
};
$("pb-find").onclick = () => {
  const phone = book.find(pbName());
  say("pb-msg", phone !== null ? `Телефон: ${phone}` : "Контакт не найден", phone !== null);
};
$("pb-update").onclick = () => {
  const ok = book.update(pbName(), pbPhone());
  say("pb-msg", ok ? "Телефон изменён" : "Контакт не найден", ok);
  renderBook();
};
$("pb-delete").onclick = () => {
  const ok = book.delete(pbName());
  say("pb-msg", ok ? "Контакт удалён" : "Контакт не найден", ok);
  renderBook();
};

// ---------- ТЕСТЫ ----------
const show = v => JSON.stringify(v);

function runTests() {
  const rows = [];
  const check = (title, expected, actual) =>
    rows.push({ title, expected: show(expected), actual: show(actual),
                ok: show(expected) === show(actual) });

  const b = new PhoneBook();
  b.add("Алия", "111");
  check("1. Добавление и поиск", "111", b.find("Алия"));
  check("2. Поиск в пустой книге", null, new PhoneBook().find("Алия"));
  check("3. Повторное добавление имени", false, b.add("Алия", "222"));
  check("3. Номер не перезаписан", "111", b.find("Алия"));
  check("4. Удаление несуществующего", false, b.delete("Дамир"));
  check("4. Изменение несуществующего", false, b.update("Дамир", "333"));
  b.update("Алия", "999");
  check("5. Изменение номера", "999", b.find("Алия"));
  b.delete("Алия");
  check("5. Книга пуста после удаления", 0, b.contacts.size);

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
renderBook();
