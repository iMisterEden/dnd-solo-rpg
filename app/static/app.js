"use strict";

const STAT_META = [
  { key: "str", label: "СИЛ" },
  { key: "dex", label: "ЛОВ" },
  { key: "con", label: "ТЕЛ" },
  { key: "int", label: "ИНТ" },
  { key: "wis", label: "МУД" },
  { key: "cha", label: "ХАР" },
];

const state = {
  user: null,
  authMode: "login",
  templates: [],
  characters: [],
  activeCharacter: null,
  creatorInventory: ["Длинный меч", "Кожаный доспех", "Факел (2 шт.)"],
  isStreaming: false,
  pendingDeleteId: null,
};

// Views
const views = {
  auth: document.getElementById("auth-view"),
  hub: document.getElementById("hub-view"),
  creator: document.getElementById("creator-view"),
  game: document.getElementById("game-view"),
};

// Auth DOM
const tabLogin = document.getElementById("tab-login");
const tabRegister = document.getElementById("tab-register");
const authForm = document.getElementById("auth-form");
const authUsername = document.getElementById("auth-username");
const authPassword = document.getElementById("auth-password");
const authError = document.getElementById("auth-error");
const authSubmitBtn = document.getElementById("auth-submit-btn");

// Hub DOM
const hubUsername = document.getElementById("hub-username");
const hubError = document.getElementById("hub-error");
const hubEmpty = document.getElementById("hub-empty");
const charactersGrid = document.getElementById("characters-grid");
const btnGoCreator = document.getElementById("btn-go-creator");
const btnEmptyCreate = document.getElementById("btn-empty-create");
const btnLogout = document.getElementById("btn-logout");

// Creator DOM
const btnCreatorBack = document.getElementById("btn-creator-back");
const templatesGrid = document.getElementById("templates-grid");
const creatorForm = document.getElementById("creator-form");
const charNameInput = document.getElementById("char-name");
const charLocationInput = document.getElementById("char-location");
const charRaceInput = document.getElementById("char-race");
const charClassInput = document.getElementById("char-class");
const charMaxHpInput = document.getElementById("char-max-hp");
const charAcInput = document.getElementById("char-ac");
const charBackstoryInput = document.getElementById("char-backstory");
const inventoryInput = document.getElementById("inventory-input");
const btnAddItem = document.getElementById("btn-add-item");
const inventoryTags = document.getElementById("inventory-tags");
const creatorError = document.getElementById("creator-error");
const btnCreateCharacter = document.getElementById("btn-create-character");
const statInputs = document.querySelectorAll(".stat-input");

// Game DOM
const btnGameBack = document.getElementById("btn-game-back");
const btnToggleSheet = document.getElementById("btn-toggle-sheet");
const sheetBody = document.getElementById("sheet-body");
const sheetName = document.getElementById("sheet-name");
const sheetSubtitle = document.getElementById("sheet-subtitle");
const sheetHpText = document.getElementById("sheet-hp-text");
const sheetHpFill = document.getElementById("sheet-hp-fill");
const sheetAc = document.getElementById("sheet-ac");
const sheetStats = document.getElementById("sheet-stats");
const sheetLocation = document.getElementById("sheet-location");
const sheetInventory = document.getElementById("sheet-inventory");
const sheetBackstory = document.getElementById("sheet-backstory");
const chatLog = document.getElementById("chat-log");
const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const sendBtn = document.getElementById("send-btn");

// Modal DOM
const confirmModal = document.getElementById("confirm-modal");
const confirmText = document.getElementById("confirm-text");
const btnConfirmCancel = document.getElementById("btn-confirm-cancel");
const btnConfirmDelete = document.getElementById("btn-confirm-delete");

function showView(viewKey) {
  Object.entries(views).forEach(([key, el]) => {
    el.classList.toggle("hidden", key !== viewKey);
  });
}

function formatMod(value) {
  const mod = Math.floor((Number(value) - 10) / 2);
  return mod >= 0 ? `+${mod}` : String(mod);
}

function showInlineError(el, message) {
  el.textContent = message;
  el.classList.remove("hidden");
}

function clearInlineError(el) {
  el.textContent = "";
  el.classList.add("hidden");
}

function extractApiError(data, fallback) {
  if (!data) return fallback;
  if (typeof data.detail === "string") return data.detail;
  if (Array.isArray(data.detail) && data.detail.length > 0) {
    return data.detail.map((item) => item.msg || fallback).join("; ");
  }
  return fallback;
}

async function apiFetch(url, options = {}) {
  const response = await fetch(url, {
    credentials: "same-origin",
    ...options,
  });
  if (response.status === 401 && !url.startsWith("/auth/")) {
    state.user = null;
    state.activeCharacter = null;
    showView("auth");
    throw new Error("Сессия истекла. Пожалуйста, войдите снова.");
  }
  return response;
}

// --- Safe Markdown DOM Renderer ---
function appendInlineFormatting(parent, text) {
  const tokenRegex = /(\*\*[^*]+\*\*|\*[^*]+\*)/g;
  let lastIndex = 0;
  let match;

  while ((match = tokenRegex.exec(text)) !== null) {
    if (match.index > lastIndex) {
      parent.appendChild(document.createTextNode(text.slice(lastIndex, match.index)));
    }
    const token = match[0];
    if (token.startsWith("**") && token.endsWith("**")) {
      const strong = document.createElement("strong");
      strong.textContent = token.slice(2, -2);
      parent.appendChild(strong);
    } else {
      const em = document.createElement("em");
      em.textContent = token.slice(1, -1);
      parent.appendChild(em);
    }
    lastIndex = tokenRegex.lastIndex;
  }

  if (lastIndex < text.length) {
    parent.appendChild(document.createTextNode(text.slice(lastIndex)));
  }
}

function renderFormattedBody(container, content) {
  container.replaceChildren();
  const paragraphs = content.split(/\n{2,}/);
  for (const para of paragraphs) {
    const p = document.createElement("p");
    const lines = para.split("\n");
    lines.forEach((line, idx) => {
      appendInlineFormatting(p, line);
      if (idx < lines.length - 1) {
        p.appendChild(document.createElement("br"));
      }
    });
    container.appendChild(p);
  }
}

// --- Auth View ---
function setAuthMode(mode) {
  state.authMode = mode;
  clearInlineError(authError);
  const isLogin = mode === "login";
  tabLogin.classList.toggle("active", isLogin);
  tabRegister.classList.toggle("active", !isLogin);
  tabLogin.setAttribute("aria-selected", String(isLogin));
  tabRegister.setAttribute("aria-selected", String(!isLogin));
  authPassword.setAttribute("autocomplete", isLogin ? "current-password" : "new-password");
  authSubmitBtn.textContent = isLogin ? "Войти в таверну" : "Создать учётную запись";
}

async function handleAuthSubmit(event) {
  event.preventDefault();
  clearInlineError(authError);

  const username = authUsername.value.trim();
  const password = authPassword.value;
  if (username.length < 3 || username.length > 30 || /\s/.test(username)) {
    showInlineError(authError, "Имя игрока должно содержать от 3 до 30 символов без пробелов.");
    return;
  }
  if (password.length < 6) {
    showInlineError(authError, "Пароль должен содержать минимум 6 символов.");
    return;
  }

  authSubmitBtn.disabled = true;
  const endpoint = state.authMode === "login" ? "/auth/login" : "/auth/register";
  try {
    const response = await apiFetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });
    const data = await response.json().catch(() => null);
    if (!response.ok) {
      showInlineError(authError, extractApiError(data, "Ошибка авторизации."));
      return;
    }
    state.user = data;
    authPassword.value = "";
    await openHubView();
  } catch (err) {
    showInlineError(authError, err.message || "Не удалось связаться с сервером.");
  } finally {
    authSubmitBtn.disabled = false;
  }
}

async function handleLogout() {
  await apiFetch("/auth/logout", { method: "POST" }).catch(() => {});
  state.user = null;
  state.characters = [];
  state.activeCharacter = null;
  showView("auth");
}

// --- Character Hub View ---
async function openHubView() {
  showView("hub");
  hubUsername.textContent = state.user ? state.user.username : "";
  clearInlineError(hubError);
  await loadCharacters();
}

async function loadCharacters() {
  try {
    const response = await apiFetch("/characters");
    const data = await response.json().catch(() => null);
    if (!response.ok) {
      showInlineError(hubError, extractApiError(data, "Не удалось загрузить персонажей."));
      return;
    }
    state.characters = data || [];
    renderCharactersHub();
  } catch (err) {
    showInlineError(hubError, err.message || "Ошибка загрузки списка героев.");
  }
}

function renderCharactersHub() {
  charactersGrid.replaceChildren();
  const hasChars = state.characters.length > 0;
  hubEmpty.classList.toggle("hidden", hasChars);

  for (const ch of state.characters) {
    const card = document.createElement("article");
    card.className = "char-card";

    const head = document.createElement("div");
    head.className = "char-card-head";
    const title = document.createElement("h3");
    title.textContent = ch.name;
    const sub = document.createElement("div");
    sub.className = "char-card-sub";
    sub.textContent = `${ch.race} • ${ch.char_class} • Уровень ${ch.level}`;
    head.append(title, sub);

    const meta = document.createElement("div");
    meta.className = "char-card-meta";
    const hpPill = document.createElement("span");
    hpPill.className = "meta-pill";
    hpPill.textContent = `ОЗ: ${ch.hp}/${ch.max_hp}`;
    const acPill = document.createElement("span");
    acPill.className = "meta-pill";
    acPill.textContent = `КД: ${ch.ac}`;
    meta.append(hpPill, acPill);

    const loc = document.createElement("div");
    loc.className = "char-card-loc";
    loc.textContent = `Локация: ${ch.current_location}`;

    const actions = document.createElement("div");
    actions.className = "char-card-actions";

    const playBtn = document.createElement("button");
    playBtn.type = "button";
    playBtn.className = "btn btn-primary";
    playBtn.textContent = "Продолжить игру";
    playBtn.addEventListener("click", () => openGameView(ch));

    const delBtn = document.createElement("button");
    delBtn.type = "button";
    delBtn.className = "btn btn-danger";
    delBtn.textContent = "Удалить";
    delBtn.addEventListener("click", () => requestDeleteCharacter(ch));

    actions.append(playBtn, delBtn);
    card.append(head, meta, loc, actions);
    charactersGrid.appendChild(card);
  }
}

function requestDeleteCharacter(character) {
  state.pendingDeleteId = character.id;
  confirmText.textContent = `Персонаж «${character.name}» и вся история его приключения будут удалены безвозвратно.`;
  confirmModal.classList.remove("hidden");
}

function closeDeleteModal() {
  state.pendingDeleteId = null;
  confirmModal.classList.add("hidden");
}

async function confirmDeleteCharacter() {
  if (!state.pendingDeleteId) return;
  const targetId = state.pendingDeleteId;
  btnConfirmDelete.disabled = true;
  try {
    const response = await apiFetch(`/characters/${targetId}`, { method: "DELETE" });
    if (!response.ok) {
      const data = await response.json().catch(() => null);
      showInlineError(hubError, extractApiError(data, "Не удалось удалить персонажа."));
    } else {
      state.characters = state.characters.filter((c) => c.id !== targetId);
      renderCharactersHub();
    }
  } catch (err) {
    showInlineError(hubError, err.message || "Ошибка при удалении персонажа.");
  } finally {
    btnConfirmDelete.disabled = false;
    closeDeleteModal();
  }
}

// --- Character Creator View ---
async function openCreatorView() {
  showView("creator");
  clearInlineError(creatorError);
  renderInventoryTags();
  updateAllStatModifiers();
  if (state.templates.length === 0) {
    await loadTemplates();
  }
}

async function loadTemplates() {
  try {
    const response = await apiFetch("/characters/templates");
    if (!response.ok) return;
    state.templates = await response.json();
    renderTemplates();
  } catch (err) {
    console.error("Failed to fetch templates:", err);
  }
}

function renderTemplates() {
  templatesGrid.replaceChildren();
  for (const tpl of state.templates) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "template-card";

    const title = document.createElement("div");
    title.className = "template-title";
    title.textContent = tpl.title;

    const tagline = document.createElement("div");
    tagline.className = "template-tagline";
    tagline.textContent = tpl.tagline;

    btn.append(title, tagline);
    btn.addEventListener("click", () => {
      document.querySelectorAll(".template-card").forEach((el) => el.classList.remove("selected"));
      btn.classList.add("selected");
      applyTemplate(tpl);
    });
    templatesGrid.appendChild(btn);
  }
}

function applyTemplate(tpl) {
  charNameInput.value = tpl.name;
  charRaceInput.value = tpl.race;
  charClassInput.value = tpl.char_class;
  charLocationInput.value = tpl.current_location;
  charMaxHpInput.value = tpl.max_hp;
  charAcInput.value = tpl.ac;
  charBackstoryInput.value = tpl.backstory;

  statInputs.forEach((input) => {
    const key = input.dataset.stat;
    if (key && tpl.stats[key] !== undefined) {
      input.value = tpl.stats[key];
    }
  });
  updateAllStatModifiers();

  state.creatorInventory = [...tpl.inventory];
  renderInventoryTags();
}

function updateAllStatModifiers() {
  statInputs.forEach((input) => {
    const key = input.dataset.stat;
    const modEl = document.getElementById(`mod-${key}`);
    if (modEl) {
      modEl.textContent = formatMod(input.value || 10);
    }
  });
}

function renderInventoryTags() {
  inventoryTags.replaceChildren();
  state.creatorInventory.forEach((item, index) => {
    const tag = document.createElement("span");
    tag.className = "inv-tag";

    const text = document.createElement("span");
    text.textContent = item;

    const removeBtn = document.createElement("button");
    removeBtn.type = "button";
    removeBtn.className = "inv-tag-remove";
    removeBtn.textContent = "×";
    removeBtn.setAttribute("aria-label", `Удалить ${item}`);
    removeBtn.addEventListener("click", () => {
      state.creatorInventory.splice(index, 1);
      renderInventoryTags();
    });

    tag.append(text, removeBtn);
    inventoryTags.appendChild(tag);
  });
}

function addInventoryItem() {
  const raw = inventoryInput.value.trim();
  if (!raw) return;
  state.creatorInventory.push(raw);
  inventoryInput.value = "";
  renderInventoryTags();
}

async function handleCreateCharacter(event) {
  event.preventDefault();
  clearInlineError(creatorError);

  if (inventoryInput.value.trim()) {
    addInventoryItem();
  }

  const statsPayload = {};
  for (const input of statInputs) {
    const val = Number(input.value);
    if (!Number.isInteger(val) || val < 3 || val > 20) {
      showInlineError(creatorError, "Все характеристики должны быть целыми числами от 3 до 20.");
      return;
    }
    statsPayload[input.dataset.stat] = val;
  }

  const maxHp = Number(charMaxHpInput.value);
  const ac = Number(charAcInput.value);
  const payload = {
    name: charNameInput.value.trim(),
    race: charRaceInput.value.trim(),
    char_class: charClassInput.value.trim(),
    current_location: charLocationInput.value.trim(),
    level: 1,
    max_hp: maxHp,
    hp: maxHp,
    ac,
    stats: statsPayload,
    inventory: state.creatorInventory,
    backstory: charBackstoryInput.value.trim(),
  };

  if (!payload.name || !payload.race || !payload.char_class || !payload.current_location) {
    showInlineError(creatorError, "Заполните имя, расу, класс и стартовую локацию героя.");
    return;
  }

  btnCreateCharacter.disabled = true;
  try {
    const response = await apiFetch("/characters", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await response.json().catch(() => null);
    if (!response.ok) {
      showInlineError(creatorError, extractApiError(data, "Ошибка при создании персонажа."));
      return;
    }
    await openGameView(data);
  } catch (err) {
    showInlineError(creatorError, err.message || "Не удалось создать персонажа.");
  } finally {
    btnCreateCharacter.disabled = false;
  }
}

// --- Game View ---
function renderCharacterSheet(character) {
  sheetName.textContent = character.name;
  sheetSubtitle.textContent = `${character.race} • ${character.char_class} • Уровень ${character.level}`;
  sheetHpText.textContent = `${character.hp} / ${character.max_hp}`;
  const hpPct = Math.max(0, Math.min(100, Math.round((character.hp / Math.max(1, character.max_hp)) * 100)));
  sheetHpFill.style.width = `${hpPct}%`;
  sheetAc.textContent = String(character.ac);
  sheetLocation.textContent = character.current_location;
  sheetBackstory.textContent = character.backstory ? character.backstory : "Предыстория не указана.";

  sheetStats.replaceChildren();
  for (const { key, label } of STAT_META) {
    const score = Number(character.stats[key] ?? 10);
    const cell = document.createElement("div");
    cell.className = "sheet-stat-cell";

    const labelEl = document.createElement("div");
    labelEl.className = "sheet-stat-label";
    labelEl.textContent = label;

    const modEl = document.createElement("div");
    modEl.className = "sheet-stat-val";
    modEl.textContent = formatMod(score);

    const scoreEl = document.createElement("div");
    scoreEl.className = "sheet-stat-score";
    scoreEl.textContent = String(score);

    cell.append(labelEl, modEl, scoreEl);
    sheetStats.appendChild(cell);
  }

  sheetInventory.replaceChildren();
  if (!character.inventory || character.inventory.length === 0) {
    const emptyLi = document.createElement("li");
    emptyLi.textContent = "Пусто";
    sheetInventory.appendChild(emptyLi);
  } else {
    for (const item of character.inventory) {
      const li = document.createElement("li");
      li.textContent = item;
      sheetInventory.appendChild(li);
    }
  }
}

function scrollChatToBottom() {
  chatLog.scrollTop = chatLog.scrollHeight;
}

function createMessageNode(role, content) {
  const article = document.createElement("article");
  article.className = `message ${role}`;

  if (role !== "error") {
    const label = document.createElement("div");
    label.className = "message-role";
    label.textContent = role === "user" ? state.activeCharacter?.name || "Игрок" : "Мастер Подземелий";
    article.appendChild(label);
  }

  const body = document.createElement("div");
  body.className = "message-body";
  if (content) {
    renderFormattedBody(body, content);
  }
  article.appendChild(body);
  chatLog.appendChild(article);
  scrollChatToBottom();
  return { article, body };
}

function setStreamingState(isStreaming, indicatorText = "Мастер Подземелий плетёт нить судьбы...") {
  state.isStreaming = isStreaming;
  messageInput.disabled = isStreaming;
  sendBtn.disabled = isStreaming;
  btnGameBack.disabled = isStreaming;

  const existing = document.getElementById("typing-indicator");
  if (isStreaming && !existing) {
    const indicator = document.createElement("div");
    indicator.id = "typing-indicator";
    indicator.className = "typing-indicator";
    indicator.textContent = indicatorText;
    chatLog.appendChild(indicator);
    scrollChatToBottom();
  } else if (!isStreaming && existing) {
    existing.remove();
  }
}

function removeTypingIndicator() {
  const existing = document.getElementById("typing-indicator");
  if (existing) existing.remove();
}

function autoResizeInput() {
  messageInput.style.height = "auto";
  messageInput.style.height = `${Math.min(messageInput.scrollHeight, 160)}px`;
}

async function consumeSseStream(response, onToken) {
  if (!response.body) {
    throw new Error("Потоковый ответ недоступен.");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buffer = "";
  let accumulated = "";
  let assistantNode = null;

  const processBlock = (block) => {
    for (const line of block.split("\n")) {
      if (!line.startsWith("data:")) continue;
      const jsonStr = line.slice(5).trim();
      if (!jsonStr) continue;
      const event = JSON.parse(jsonStr);
      if (event.type === "error") {
        throw new Error(event.detail || "Ошибка генерации ответа.");
      }
      if (event.type === "token" && event.content) {
        if (!assistantNode) {
          removeTypingIndicator();
          assistantNode = createMessageNode("assistant", "");
        }
        accumulated += event.content;
        onToken(assistantNode.body, accumulated);
      }
    }
  };

  try {
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const blocks = buffer.split("\n\n");
      buffer = blocks.pop() ?? "";
      for (const block of blocks) {
        processBlock(block);
      }
    }
    buffer += decoder.decode();
    if (buffer.trim()) {
      processBlock(buffer);
    }
    if (!accumulated.trim()) {
      throw new Error("Мастер Подземелий не прислал ответ.");
    }
  } catch (err) {
    if (assistantNode && assistantNode.article.parentNode) {
      assistantNode.article.remove();
    }
    throw err;
  }
}

async function openGameView(character) {
  state.activeCharacter = character;
  showView("game");
  sheetBody.classList.toggle("collapsed", window.innerWidth <= 860);
  renderCharacterSheet(character);
  chatLog.replaceChildren();

  try {
    const response = await apiFetch(`/characters/${character.id}/messages`);
    const data = await response.json().catch(() => null);
    if (!response.ok) {
      createMessageNode("error", extractApiError(data, "Не удалось загрузить историю кампании."));
      return;
    }

    if (data.length > 0) {
      for (const msg of data) {
        createMessageNode(msg.role, msg.content);
      }
      messageInput.focus();
      return;
    }

    await startOpeningScene(character.id);
  } catch (err) {
    createMessageNode("error", err.message || "Ошибка загрузки кампании.");
  }
}

async function startOpeningScene(characterId) {
  setStreamingState(true, "Мастер Подземелий открывает первую сцену...");
  try {
    const response = await apiFetch(`/characters/${characterId}/start`, {
      method: "POST",
    });

    if (response.status === 409) {
      const reload = await apiFetch(`/characters/${characterId}/messages`);
      if (reload.ok) {
        const msgs = await reload.json();
        msgs.forEach((m) => createMessageNode(m.role, m.content));
      }
      return;
    }

    if (!response.ok) {
      const data = await response.json().catch(() => null);
      throw new Error(extractApiError(data, "Не удалось начать приключение."));
    }

    await consumeSseStream(response, (bodyEl, fullText) => {
      renderFormattedBody(bodyEl, fullText);
      scrollChatToBottom();
    });
  } catch (err) {
    createMessageNode("error", `Не удалось начать сцену: ${err.message}`);
  } finally {
    setStreamingState(false);
    messageInput.focus();
  }
}

async function handleSendMessage(event) {
  event.preventDefault();
  const text = messageInput.value.trim();
  if (!text || state.isStreaming || !state.activeCharacter) return;

  const userNode = createMessageNode("user", text);
  messageInput.value = "";
  autoResizeInput();
  setStreamingState(true);

  try {
    const response = await apiFetch(`/characters/${state.activeCharacter.id}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });

    if (!response.ok) {
      const data = await response.json().catch(() => null);
      throw new Error(extractApiError(data, `Ошибка сервера (${response.status})`));
    }

    await consumeSseStream(response, (bodyEl, fullText) => {
      renderFormattedBody(bodyEl, fullText);
      scrollChatToBottom();
    });
  } catch (err) {
    if (userNode && userNode.article.parentNode) {
      userNode.article.remove();
    }
    messageInput.value = text;
    autoResizeInput();
    createMessageNode("error", `Хроника прервана: ${err.message}`);
  } finally {
    setStreamingState(false);
    messageInput.focus();
  }
}

// --- Event Listeners ---
tabLogin.addEventListener("click", () => setAuthMode("login"));
tabRegister.addEventListener("click", () => setAuthMode("register"));
authForm.addEventListener("submit", handleAuthSubmit);
btnLogout.addEventListener("click", handleLogout);

btnGoCreator.addEventListener("click", openCreatorView);
btnEmptyCreate.addEventListener("click", openCreatorView);
btnCreatorBack.addEventListener("click", openHubView);
btnAddItem.addEventListener("click", addInventoryItem);
inventoryInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    addInventoryItem();
  }
});
statInputs.forEach((input) => input.addEventListener("input", updateAllStatModifiers));
creatorForm.addEventListener("submit", handleCreateCharacter);

btnConfirmCancel.addEventListener("click", closeDeleteModal);
btnConfirmDelete.addEventListener("click", confirmDeleteCharacter);

btnGameBack.addEventListener("click", openHubView);
btnToggleSheet.addEventListener("click", () => {
  sheetBody.classList.toggle("collapsed");
});

chatForm.addEventListener("submit", handleSendMessage);
messageInput.addEventListener("input", autoResizeInput);
messageInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    handleSendMessage(e);
  }
});

// --- Boot ---
window.addEventListener("DOMContentLoaded", async () => {
  try {
    const response = await fetch("/auth/me", { credentials: "same-origin" });
    if (response.ok) {
      state.user = await response.json();
      await openHubView();
      return;
    }
  } catch (err) {
    console.error("Auth check failed:", err);
  }
  showView("auth");
});
