"use strict";

const LANG_STORAGE_KEY = "app_lang";

const I18N = {
  en: {
    pageTitle: "Chronicles of the Abyss — Solo D&D 5e",
    brandTitle: "Chronicles of the Abyss",
    brandSubtitle: "Solo D&D 5e Campaign • Dark Fantasy",
    tabLogin: "Sign In",
    tabRegister: "Register",
    labelUsername: "Player Name",
    placeholderUsername: "3–30 characters, no spaces",
    labelPassword: "Password",
    placeholderPassword: "Minimum 6 characters",
    btnLoginSubmit: "Enter the Tavern",
    btnRegisterSubmit: "Create Account",
    hubPlayerPrefix: "Player:",
    btnCreateCharacter: "+ Create Character",
    btnLogout: "Sign Out",
    hubHeading: "Your Heroes",
    hubDesc: "Choose a hero to resume your chronicle or forge a new adventurer.",
    hubEmptyText: "You have no heroes yet.",
    btnEmptyCreate: "+ Create First Character",
    btnBackToHub: "← Back to Character Hub",
    btnBackShort: "← Back",
    creatorHeading: "Character Creator",
    templatesHeading: "Quick Templates",
    templatesDesc: "Pick a dark-fantasy archetype to autofill the sheet, or customize everything below.",
    sheetFormHeading: "Character Sheet",
    labelCharName: "Hero Name *",
    placeholderCharName: "e.g., Garrick",
    labelStartLocation: "Starting Location *",
    defaultStartLocation: "The Broken Blade Tavern",
    labelRace: "Race *",
    placeholderRace: "Human, Tiefling...",
    labelClass: "Class *",
    placeholderClass: "Fighter, Rogue, Wizard...",
    labelMaxHp: "Max HP *",
    labelAc: "Armor Class (AC) *",
    labelStatsRange: "Ability Scores (3–20)",
    labelInventory: "Inventory & Gear",
    placeholderInventory: "Add item (e.g., Torch)",
    btnAddItem: "Add",
    labelBackstory: "Backstory",
    placeholderBackstory: "Brief hero history, motives, scars, and secrets...",
    btnCreateAndStart: "Create & Begin Adventure",
    btnMobileSheet: "Sheet",
    sheetHpLabel: "Hit Points (HP)",
    sheetAcLabel: "AC",
    sheetStatsHeading: "Ability Scores",
    sheetLocationHeading: "Current Location",
    sheetInventoryHeading: "Inventory",
    sheetBackstoryHeading: "Backstory",
    chatTitle: "Adventure Chronicle",
    chatSubtitle: "Dungeon Master • Solo Campaign",
    placeholderChat: "Your action or words...",
    btnSendAction: "Act",
    chatHint: "Enter to send • Shift+Enter for new line",
    modalDeleteTitle: "Delete character?",
    btnCancel: "Cancel",
    btnDeleteForever: "Delete Forever",
    dmRole: "Dungeon Master",
    playerFallbackRole: "Adventurer",
    levelLabel: "Level",
    hpShort: "HP",
    acShort: "AC",
    locationLabel: "Location",
    btnContinueGame: "Continue",
    btnDelete: "Delete",
    emptyInventory: "Empty",
    emptyBackstory: "No backstory provided.",
    removeItemAria: "Remove",
    deleteConfirmText: (name) =>
      `Hero "${name}" and their entire campaign chronicle will be permanently deleted.`,
    typingOpening: "The Dungeon Master is preparing the opening scene...",
    typingTurn: "The Dungeon Master is weaving the tale...",
    errSessionExpired: "Your session has expired. Please sign in again.",
    errUsernameInvalid: "Player name must be 3–30 characters with no spaces.",
    errPasswordInvalid: "Password must be at least 6 characters (max 72 bytes).",
    errUserExists: "A player with this name already exists.",
    errInvalidCreds: "Invalid player name or password.",
    errAuthGeneric: "Authentication failed.",
    errNetwork: "Could not reach the server.",
    errLoadChars: "Failed to load characters.",
    errDeleteChar: "Failed to delete character.",
    errStatsRange: "All ability scores must be whole numbers between 3 and 20.",
    errRequiredFields: "Please fill in hero name, race, class, and starting location.",
    errCreateChar: "Failed to create character.",
    errLoadHistory: "Failed to load campaign history.",
    errStartScenePrefix: "Could not start the opening scene:",
    errStartGeneric: "Failed to start the campaign.",
    errStreamUnavailable: "Streaming response is unavailable.",
    errEmptyReply: "The Dungeon Master fell silent.",
    errChatInterrupted: "Chronicle interrupted:",
    errServerStatus: (status) => `Server error (${status})`,
    defaultInventory: ["Longsword", "Leather Armor", "Torch (2)"],
    stats: [
      { key: "str", label: "STR" },
      { key: "dex", label: "DEX" },
      { key: "con", label: "CON" },
      { key: "int", label: "INT" },
      { key: "wis", label: "WIS" },
      { key: "cha", label: "CHA" },
    ],
  },
  ru: {
    pageTitle: "Хроники Бездны — Соло D&D 5e",
    brandTitle: "Хроники Бездны",
    brandSubtitle: "Соло-кампания D&D 5e • Тёмное фэнтези",
    tabLogin: "Вход",
    tabRegister: "Регистрация",
    labelUsername: "Имя игрока",
    placeholderUsername: "От 3 до 30 символов без пробелов",
    labelPassword: "Пароль",
    placeholderPassword: "Минимум 6 символов",
    btnLoginSubmit: "Войти в таверну",
    btnRegisterSubmit: "Создать учётную запись",
    hubPlayerPrefix: "Игрок:",
    btnCreateCharacter: "+ Создать персонажа",
    btnLogout: "Выйти",
    hubHeading: "Ваши герои",
    hubDesc: "Выберите героя для продолжения хроники или создайте нового искателя приключений.",
    hubEmptyText: "У вас пока нет ни одного героя.",
    btnEmptyCreate: "+ Создать первого персонажа",
    btnBackToHub: "← К выбору персонажа",
    btnBackShort: "← Назад",
    creatorHeading: "Создание персонажа",
    templatesHeading: "Быстрые шаблоны",
    templatesDesc: "Выберите готовый архетип тёмного фэнтези или настройте характеристики вручную ниже.",
    sheetFormHeading: "Лист героя",
    labelCharName: "Имя героя *",
    placeholderCharName: "Например: Гаррик",
    labelStartLocation: "Стартовая локация *",
    defaultStartLocation: "Трактир «Сломанный Клинок»",
    labelRace: "Раса *",
    placeholderRace: "Человек, Тифлинг...",
    labelClass: "Класс *",
    placeholderClass: "Воин, Плут, Волшебник...",
    labelMaxHp: "Макс. ОЗ (HP) *",
    labelAc: "Класс Доспеха (КД / AC) *",
    labelStatsRange: "Характеристики (3–20)",
    labelInventory: "Инвентарь и снаряжение",
    placeholderInventory: "Добавить предмет (например: Факел)",
    btnAddItem: "Добавить",
    labelBackstory: "Предыстория",
    placeholderBackstory: "Краткая история героя, его мотивы, шрамы и тайны...",
    btnCreateAndStart: "Создать и начать приключение",
    btnMobileSheet: "Лист",
    sheetHpLabel: "Здоровье (ОЗ)",
    sheetAcLabel: "КД",
    sheetStatsHeading: "Характеристики",
    sheetLocationHeading: "Текущая локация",
    sheetInventoryHeading: "Инвентарь",
    sheetBackstoryHeading: "Предыстория",
    chatTitle: "Хроника приключения",
    chatSubtitle: "Мастер подземелий • Соло-кампания",
    placeholderChat: "Ваше действие или слова...",
    btnSendAction: "Действовать",
    chatHint: "Enter — отправить • Shift+Enter — новая строка",
    modalDeleteTitle: "Удалить персонажа?",
    btnCancel: "Отмена",
    btnDeleteForever: "Удалить навсегда",
    dmRole: "Мастер подземелий",
    playerFallbackRole: "Игрок",
    levelLabel: "Уровень",
    hpShort: "ОЗ",
    acShort: "КД",
    locationLabel: "Локация",
    btnContinueGame: "Продолжить игру",
    btnDelete: "Удалить",
    emptyInventory: "Пусто",
    emptyBackstory: "Предыстория не указана.",
    removeItemAria: "Удалить",
    deleteConfirmText: (name) =>
      `Персонаж «${name}» и вся история его приключения будут удалены безвозвратно.`,
    typingOpening: "Мастер подземелий открывает первую сцену...",
    typingTurn: "Мастер подземелий плетёт нить судьбы...",
    errSessionExpired: "Сессия истекла. Пожалуйста, войдите снова.",
    errUsernameInvalid: "Имя игрока должно содержать от 3 до 30 символов без пробелов.",
    errPasswordInvalid: "Пароль должен содержать минимум 6 символов (до 72 байт).",
    errUserExists: "Пользователь с таким именем уже существует.",
    errInvalidCreds: "Неверное имя пользователя или пароль.",
    errAuthGeneric: "Ошибка авторизации.",
    errNetwork: "Не удалось связаться с сервером.",
    errLoadChars: "Не удалось загрузить персонажей.",
    errDeleteChar: "Не удалось удалить персонажа.",
    errStatsRange: "Все характеристики должны быть целыми числами от 3 до 20.",
    errRequiredFields: "Заполните имя, расу, класс и стартовую локацию героя.",
    errCreateChar: "Ошибка при создании персонажа.",
    errLoadHistory: "Не удалось загрузить историю кампании.",
    errStartScenePrefix: "Не удалось начать сцену:",
    errStartGeneric: "Не удалось начать приключение.",
    errStreamUnavailable: "Потоковый ответ недоступен.",
    errEmptyReply: "Мастер подземелий не прислал ответ.",
    errChatInterrupted: "Хроника прервана:",
    errServerStatus: (status) => `Ошибка сервера (${status})`,
    defaultInventory: ["Длинный меч", "Кожаный доспех", "Факел (2 шт.)"],
    stats: [
      { key: "str", label: "СИЛ" },
      { key: "dex", label: "ЛОВ" },
      { key: "con", label: "ТЕЛ" },
      { key: "int", label: "ИНТ" },
      { key: "wis", label: "МУД" },
      { key: "cha", label: "ХАР" },
    ],
  },
};

function getInitialLang() {
  const saved = localStorage.getItem(LANG_STORAGE_KEY);
  return saved === "ru" ? "ru" : "en";
}

const state = {
  lang: getInitialLang(),
  currentView: "auth",
  user: null,
  authMode: "login",
  templatesCache: {},
  characters: [],
  activeCharacter: null,
  creatorInventory: [],
  creatorDirty: false,
  isStreaming: false,
  pendingDeleteChar: null,
};
state.creatorInventory = [...I18N[state.lang].defaultInventory];

function t(key) {
  return I18N[state.lang][key];
}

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
const sheetPanel = document.getElementById("sheet-panel");
const sheetBackdrop = document.getElementById("sheet-backdrop");
const btnGameBack = document.getElementById("btn-game-back");
const btnMobileBack = document.getElementById("btn-mobile-back");
const btnToggleSheet = document.getElementById("btn-toggle-sheet");
const btnCloseSheet = document.getElementById("btn-close-sheet");
const mobileVitalsPill = document.getElementById("mobile-vitals-pill");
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

const langButtons = document.querySelectorAll(".lang-btn");

function setMobileDrawerOpen(isOpen) {
  sheetPanel.classList.toggle("drawer-open", isOpen);
  sheetBackdrop.classList.toggle("hidden", !isOpen);
}

function showView(viewKey) {
  setMobileDrawerOpen(false);
  state.currentView = viewKey;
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
    throw new Error(t("errSessionExpired"));
  }
  return response;
}

// --- Localization ---
function applyStaticTranslations() {
  document.documentElement.lang = state.lang;
  document.title = t("pageTitle");

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    if (key && typeof t(key) === "string") {
      el.textContent = t(key);
    }
  });

  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    const key = el.dataset.i18nPlaceholder;
    if (key && typeof t(key) === "string") {
      el.setAttribute("placeholder", t(key));
    }
  });

  t("stats").forEach(({ key, label }) => {
    const labelEl = document.querySelector(`[data-stat-label="${key}"]`);
    if (labelEl) {
      labelEl.textContent = label;
    }
  });

  langButtons.forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.lang === state.lang);
  });

  authSubmitBtn.textContent =
    state.authMode === "login" ? t("btnLoginSubmit") : t("btnRegisterSubmit");
}

async function setLanguage(newLang) {
  if (newLang !== "en" && newLang !== "ru") return;
  if (newLang === state.lang) return;

  const prevDefaultLoc = I18N[state.lang].defaultStartLocation;
  state.lang = newLang;
  localStorage.setItem(LANG_STORAGE_KEY, newLang);

  applyStaticTranslations();

  if (!state.creatorDirty) {
    state.creatorInventory = [...t("defaultInventory")];
    if (charLocationInput.value === prevDefaultLoc) {
      charLocationInput.value = t("defaultStartLocation");
    }
  }

  if (state.currentView === "hub") {
    renderCharactersHub();
  } else if (state.currentView === "creator") {
    renderInventoryTags();
    await loadTemplates(true);
  } else if (state.currentView === "game" && state.activeCharacter) {
    renderCharacterSheet(state.activeCharacter);
    chatLog.querySelectorAll(".message.assistant .message-role").forEach((el) => {
      el.textContent = t("dmRole");
    });
  }

  if (!confirmModal.classList.contains("hidden") && state.pendingDeleteChar) {
    confirmText.textContent = t("deleteConfirmText")(state.pendingDeleteChar.name);
  }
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
  authSubmitBtn.textContent = isLogin ? t("btnLoginSubmit") : t("btnRegisterSubmit");
}

async function handleAuthSubmit(event) {
  event.preventDefault();
  clearInlineError(authError);

  const username = authUsername.value.trim();
  const password = authPassword.value;
  if (username.length < 3 || username.length > 30 || /\s/.test(username)) {
    showInlineError(authError, t("errUsernameInvalid"));
    return;
  }
  if (password.length < 6 || new TextEncoder().encode(password).length > 72) {
    showInlineError(authError, t("errPasswordInvalid"));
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
      let msg = t("errAuthGeneric");
      if (response.status === 409) msg = t("errUserExists");
      else if (response.status === 401) msg = t("errInvalidCreds");
      else msg = extractApiError(data, msg);
      showInlineError(authError, msg);
      return;
    }
    state.user = data;
    authPassword.value = "";
    await openHubView();
  } catch (err) {
    showInlineError(authError, err.message || t("errNetwork"));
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
      showInlineError(hubError, extractApiError(data, t("errLoadChars")));
      return;
    }
    state.characters = data || [];
    renderCharactersHub();
  } catch (err) {
    showInlineError(hubError, err.message || t("errLoadChars"));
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
    sub.textContent = `${ch.race} • ${ch.char_class} • ${t("levelLabel")} ${ch.level}`;
    head.append(title, sub);

    const meta = document.createElement("div");
    meta.className = "char-card-meta";
    const hpPill = document.createElement("span");
    hpPill.className = "meta-pill";
    hpPill.textContent = `${t("hpShort")}: ${ch.hp}/${ch.max_hp}`;
    const acPill = document.createElement("span");
    acPill.className = "meta-pill";
    acPill.textContent = `${t("acShort")}: ${ch.ac}`;
    meta.append(hpPill, acPill);

    const loc = document.createElement("div");
    loc.className = "char-card-loc";
    loc.textContent = `${t("locationLabel")}: ${ch.current_location}`;

    const actions = document.createElement("div");
    actions.className = "char-card-actions";

    const playBtn = document.createElement("button");
    playBtn.type = "button";
    playBtn.className = "btn btn-primary";
    playBtn.textContent = t("btnContinueGame");
    playBtn.addEventListener("click", () => openGameView(ch));

    const delBtn = document.createElement("button");
    delBtn.type = "button";
    delBtn.className = "btn btn-danger";
    delBtn.textContent = t("btnDelete");
    delBtn.addEventListener("click", () => requestDeleteCharacter(ch));

    actions.append(playBtn, delBtn);
    card.append(head, meta, loc, actions);
    charactersGrid.appendChild(card);
  }
}

function requestDeleteCharacter(character) {
  state.pendingDeleteChar = character;
  confirmText.textContent = t("deleteConfirmText")(character.name);
  confirmModal.classList.remove("hidden");
}

function closeDeleteModal() {
  state.pendingDeleteChar = null;
  confirmModal.classList.add("hidden");
}

async function confirmDeleteCharacter() {
  if (!state.pendingDeleteChar) return;
  const targetId = state.pendingDeleteChar.id;
  btnConfirmDelete.disabled = true;
  try {
    const response = await apiFetch(`/characters/${targetId}`, { method: "DELETE" });
    if (!response.ok) {
      const data = await response.json().catch(() => null);
      showInlineError(hubError, extractApiError(data, t("errDeleteChar")));
    } else {
      state.characters = state.characters.filter((c) => c.id !== targetId);
      renderCharactersHub();
    }
  } catch (err) {
    showInlineError(hubError, err.message || t("errDeleteChar"));
  } finally {
    btnConfirmDelete.disabled = false;
    closeDeleteModal();
  }
}

// --- Character Creator View ---
async function openCreatorView() {
  showView("creator");
  clearInlineError(creatorError);
  if (!state.creatorDirty) {
    charLocationInput.value = t("defaultStartLocation");
    state.creatorInventory = [...t("defaultInventory")];
  }
  renderInventoryTags();
  updateAllStatModifiers();
  await loadTemplates();
}

async function loadTemplates(forceRender = false) {
  const lang = state.lang;
  if (state.templatesCache[lang]) {
    renderTemplates(state.templatesCache[lang]);
    return;
  }
  try {
    const response = await apiFetch(`/characters/templates?lang=${lang}`);
    if (!response.ok) return;
    const templates = await response.json();
    state.templatesCache[lang] = templates;
    if (state.lang === lang || forceRender) {
      renderTemplates(templates);
    }
  } catch (err) {
    console.error("Failed to fetch templates:", err);
  }
}

function renderTemplates(templates) {
  templatesGrid.replaceChildren();
  for (const tpl of templates) {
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
  state.creatorDirty = true;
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
    removeBtn.setAttribute("aria-label", `${t("removeItemAria")} ${item}`);
    removeBtn.addEventListener("click", () => {
      state.creatorDirty = true;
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
  state.creatorDirty = true;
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
      showInlineError(creatorError, t("errStatsRange"));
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
    showInlineError(creatorError, t("errRequiredFields"));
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
      showInlineError(creatorError, extractApiError(data, t("errCreateChar")));
      return;
    }
    state.creatorDirty = false;
    await openGameView(data);
  } catch (err) {
    showInlineError(creatorError, err.message || t("errCreateChar"));
  } finally {
    btnCreateCharacter.disabled = false;
  }
}

// --- Game View ---
function renderCharacterSheet(character) {
  sheetName.textContent = character.name;
  sheetSubtitle.textContent = `${character.race} • ${character.char_class} • ${t("levelLabel")} ${character.level}`;
  sheetHpText.textContent = `${character.hp} / ${character.max_hp}`;
  mobileVitalsPill.textContent = `${character.name} • ${t("hpShort")} ${character.hp}/${character.max_hp} • ${t("acShort")} ${character.ac}`;

  const hpPct = Math.max(0, Math.min(100, Math.round((character.hp / Math.max(1, character.max_hp)) * 100)));
  sheetHpFill.style.width = `${hpPct}%`;
  sheetAc.textContent = String(character.ac);
  sheetLocation.textContent = character.current_location;
  sheetBackstory.textContent = character.backstory ? character.backstory : t("emptyBackstory");

  sheetStats.replaceChildren();
  for (const { key, label } of t("stats")) {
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
    emptyLi.textContent = t("emptyInventory");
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
    label.textContent =
      role === "user"
        ? state.activeCharacter?.name || t("playerFallbackRole")
        : t("dmRole");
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

function setStreamingState(isStreaming, indicatorText = t("typingTurn")) {
  state.isStreaming = isStreaming;
  messageInput.disabled = isStreaming;
  sendBtn.disabled = isStreaming;
  btnGameBack.disabled = isStreaming;
  btnMobileBack.disabled = isStreaming;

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
  const nextHeight = Math.min(messageInput.scrollHeight, 140);
  messageInput.style.height = `${nextHeight}px`;
  messageInput.style.overflowY = messageInput.scrollHeight > 140 ? "auto" : "hidden";
}

async function consumeSseStream(response, onToken) {
  if (!response.body) {
    throw new Error(t("errStreamUnavailable"));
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
        throw new Error(event.detail || t("errEmptyReply"));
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
      throw new Error(t("errEmptyReply"));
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
  renderCharacterSheet(character);
  chatLog.replaceChildren();

  try {
    const response = await apiFetch(`/characters/${character.id}/messages`);
    const data = await response.json().catch(() => null);
    if (!response.ok) {
      createMessageNode("error", extractApiError(data, t("errLoadHistory")));
      return;
    }

    if (data.length > 0) {
      for (const msg of data) {
        createMessageNode(msg.role, msg.content);
      }
      return;
    }

    await startOpeningScene(character.id);
  } catch (err) {
    createMessageNode("error", err.message || t("errLoadHistory"));
  }
}

async function startOpeningScene(characterId) {
  setStreamingState(true, t("typingOpening"));
  try {
    const response = await apiFetch(`/characters/${characterId}/start`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lang: state.lang }),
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
      throw new Error(extractApiError(data, t("errStartGeneric")));
    }

    await consumeSseStream(response, (bodyEl, fullText) => {
      renderFormattedBody(bodyEl, fullText);
      scrollChatToBottom();
    });
  } catch (err) {
    createMessageNode("error", `${t("errStartScenePrefix")} ${err.message}`);
  } finally {
    setStreamingState(false);
  }
}

async function handleSendMessage(event) {
  event.preventDefault();
  const text = messageInput.value.trim();
  if (!text || state.isStreaming || !state.activeCharacter) return;

  const userNode = createMessageNode("user", text);
  messageInput.value = "";
  autoResizeInput();
  setStreamingState(true, t("typingTurn"));

  try {
    const response = await apiFetch(`/characters/${state.activeCharacter.id}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text, lang: state.lang }),
    });

    if (!response.ok) {
      const data = await response.json().catch(() => null);
      throw new Error(extractApiError(data, t("errServerStatus")(response.status)));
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
    createMessageNode("error", `${t("errChatInterrupted")} ${err.message}`);
  } finally {
    setStreamingState(false);
    if (window.innerWidth > 860) {
      messageInput.focus();
    }
  }
}

// --- Event Listeners ---
langButtons.forEach((btn) => {
  btn.addEventListener("click", () => setLanguage(btn.dataset.lang));
});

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
[charNameInput, charLocationInput, charRaceInput, charClassInput, charBackstoryInput].forEach((el) => {
  el.addEventListener("input", () => {
    state.creatorDirty = true;
  });
});
statInputs.forEach((input) => input.addEventListener("input", updateAllStatModifiers));
creatorForm.addEventListener("submit", handleCreateCharacter);

btnConfirmCancel.addEventListener("click", closeDeleteModal);
btnConfirmDelete.addEventListener("click", confirmDeleteCharacter);

btnGameBack.addEventListener("click", () => {
  if (!state.isStreaming) openHubView();
});
btnMobileBack.addEventListener("click", () => {
  if (!state.isStreaming) openHubView();
});
btnToggleSheet.addEventListener("click", () => setMobileDrawerOpen(true));
btnCloseSheet.addEventListener("click", () => setMobileDrawerOpen(false));
sheetBackdrop.addEventListener("click", () => setMobileDrawerOpen(false));

chatForm.addEventListener("submit", handleSendMessage);
messageInput.addEventListener("input", autoResizeInput);
messageInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey && window.innerWidth > 860) {
    e.preventDefault();
    handleSendMessage(e);
  }
});

// --- Boot ---
window.addEventListener("DOMContentLoaded", async () => {
  applyStaticTranslations();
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
