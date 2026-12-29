const $ = id => document.getElementById(id);
const KEY = "pathpilot";
const fresh = () => ({
  dark: matchMedia("(prefers-color-scheme: dark)").matches,
  notify: true,
  profile: {},
  notes: ["Welcome to PathPilot", "Complete your profile"],
  steps: [
    { title: "Learn Git basics", details: "Commit, branch and push a small project.", done: true },
    { title: "Build a REST API", details: "Use Flask with SQLite.", done: false },
    { title: "Deploy your project", details: "Put it online and write a README.", done: false }
  ]
});
let state = fresh();
try { state = { ...state, ...JSON.parse(localStorage.getItem(KEY)) }; } catch {}
let editing = null;

const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch {} };
const icons = () => window.lucide && lucide.createIcons();
function toast(message) {
  $("toast").textContent = message;
  $("toast").classList.add("on");
  setTimeout(() => $("toast").classList.remove("on"), 1800);
}
function el(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}
function iconButton(name, label, onclick) {
  const icon = el("i");
  icon.dataset.lucide = name;
  return el("button", { className: "icon", title: label, ariaLabel: label, onclick }, icon);
}

function render() {
  document.documentElement.classList.toggle("dark", state.dark);
  $("darkBox").checked = state.dark;
  $("notifyBox").checked = state.notify;

  const query = $("search").value.toLowerCase();
  const found = state.steps.filter(s => (s.title + s.details).toLowerCase().includes(query));
  $("list").replaceChildren(...found.map(step => el("li",
    { className: "glass" + (step.done ? " complete" : "") },
    el("input", { type: "checkbox", checked: step.done, ariaLabel: "Mark complete",
      onchange: e => { step.done = e.target.checked; update(); } }),
    el("div", { className: "text" }, el("b", { textContent: step.title })),
    iconButton("eye", "View", () => openStep(step, true)),
    iconButton("pencil", "Edit", () => openStep(step)),
    iconButton("trash-2", "Delete", () => {
      if (!confirm("Delete this step?")) return;
      state.steps.splice(state.steps.indexOf(step), 1);
      update("Step deleted");
    })
  )));
  if (!found.length) $("list").append(el("p", { className: "muted", textContent: "No steps found. Add one or change your search." }));

  const done = state.steps.filter(s => s.done).length;
  const pct = state.steps.length ? Math.round(done / state.steps.length * 100) : 0;
  $("total").textContent = state.steps.length;
  $("done").textContent = done;
  $("pct").textContent = pct + "%";
  $("fill").style.width = pct + "%";
  $("hello").textContent = state.profile.name ? `Welcome, ${state.profile.name}` : "Dashboard";

  $("badge").textContent = state.notify && state.notes.length ? state.notes.length : "";
  $("notes").replaceChildren(...(state.notes.length ? state.notes : ["You're all caught up"])
    .map(text => el("li", { className: "glass", textContent: text })));
  icons();
}
function showProfile(profile) {
  state.profile = profile || {};
  for (const name of ["name", "education", "skills", "interests", "level"]) {
    if (profile) $("profileForm").elements[name].value = profile[name];
  }
  const cards = (profile?.matches ?? []).map(match => el("div", { className: "card glass" },
    el("b", { textContent: match.role }),
    el("meter", { max: 100, value: match.score }),
    el("span", { textContent: `${match.score}% match` }),
    el("button", { className: "btn", textContent: "Create learning path",
      onclick: e => createPath(match.role, e.target) })));
  $("matches").replaceChildren(...(cards.length ? cards
    : [el("p", { className: "muted", textContent: "Save your profile to see matches." })]));
  render();
}
async function request(options) {
  const response = await fetch("/api/profile", options);
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || "Request failed");
  return data.profile;
}
async function createPath(role, button) {
  if (!confirm(`Replace your current steps with a ${role} path?`)) return;
  button.disabled = true;
  button.textContent = "Creating, please wait...";
  try {
    const response = await fetch("/api/learning-path", { method: "POST",
      headers: { "Content-Type": "application/json" }, body: JSON.stringify({ role }) });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.error || "Request failed");
    state.steps = data.path.steps.map(s => ({ title: s.title, done: false,
      details: `${s.details}\n\nTime: ${s.weeks} week(s)\nResources: ${s.resources.join(", ")}\nProject: ${s.project}` }));
    state.notes = [`Missing skills for ${role}: ${data.path.missing_skills.join(", ") || "none"}`];
    $("search").value = "";
    update("Learning path ready");
    location.hash = "steps";
  } catch (error) {
    alert(error.message);
  } finally {
    button.disabled = false;
    button.textContent = "Create learning path";
  }
}
let synced = false;
let queue = Promise.resolve();
function showHistory(history) {
  $("history").replaceChildren(...history.map(item => {
    const pct = item.total ? Math.round(item.done / item.total * 100) : 0;
    const when = new Date(item.created_at.replace(" ", "T") + "Z").toLocaleString();
    return el("li", { className: "glass" },
      el("div", { className: "text" }, el("b", { textContent: `${pct}% (${item.done}/${item.total} steps)` }),
        el("br"), el("small", { textContent: when })),
      el("meter", { max: 100, value: pct, style: "width:40%" }));
  }));
}
async function progress(options) {
  const response = await fetch("/api/progress", options);
  if (!response.ok) throw new Error("Progress request failed");
  return response.json();
}
function syncSteps() {
  const body = JSON.stringify({ steps: state.steps });
  queue = queue.then(() => progress({ method: "PUT", headers: { "Content-Type": "application/json" }, body }))
    .then(data => showHistory(data.history))
    .catch(() => toast("Progress not saved. Is the app running?"));
}
async function loadProgress() {
  try {
    const data = await progress();
    synced = true;
    if (data.steps === null) return syncSteps();
    state.steps = data.steps;
    save(); render(); showHistory(data.history);
  } catch {
    toast("Could not load progress");
  }
}
function update(message) { save(); render(); if (synced) syncSteps(); if (message) toast(message); }

function openStep(step, readOnly = false) {
  editing = step;
  $("modalTitle").textContent = readOnly ? "View step" : step ? "Edit step" : "Add step";
  $("title").value = step?.title ?? "";
  $("details").value = step?.details ?? "";
  $("title").readOnly = $("details").readOnly = readOnly;
  $("saveStep").hidden = readOnly;
  $("modal").showModal();
}

function route() {
  const id = location.hash.slice(1);
  const page = document.querySelector(`section#${CSS.escape(id || "home")}`) ? id || "home" : "home";
  document.querySelectorAll("section").forEach(s => s.classList.toggle("show", s.id === page));
  document.querySelectorAll("nav a").forEach(a => a.classList.toggle("active", a.hash === "#" + page));
  $("side").classList.remove("open");
  scrollTo(0, 0);
}

$("add").onclick = () => openStep(null);
$("cancel").onclick = () => $("modal").close();
$("stepForm").onsubmit = () => {
  const data = { title: $("title").value.trim(), details: $("details").value.trim() };
  if (!data.title) return toast("Enter a title");
  if (editing) Object.assign(editing, data);
  else state.steps.push({ ...data, done: false });
  update("Step saved");
};
$("profileForm").onsubmit = async e => {
  e.preventDefault();
  const body = JSON.stringify(Object.fromEntries(new FormData(e.target)));
  try {
    showProfile(await request({ method: "POST", headers: { "Content-Type": "application/json" }, body }));
    save();
    toast("Profile saved");
    location.hash = "dashboard";
  } catch (error) {
    alert(error.message);
  }
};
$("search").oninput = () => { location.hash = "steps"; render(); };
$("menu").onclick = () => $("side").classList.toggle("open");
$("theme").onclick = () => { state.dark = !state.dark; update(); };
$("darkBox").onchange = e => { state.dark = e.target.checked; update(); };
$("notifyBox").onchange = e => { state.notify = e.target.checked; update(); };
$("clear").onclick = () => { state.notes = []; update("Notifications cleared"); };
$("reset").onclick = () => {
  if (!confirm("Reset all demo data?")) return;
  state = { ...fresh(), profile: state.profile }; update("Demo data reset");
};
addEventListener("hashchange", route);

render();
route();
request().then(showProfile).catch(() => toast("Could not load profile"));
loadProgress();
