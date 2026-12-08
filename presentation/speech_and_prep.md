# Defense Guide: *Chronicles of the Abyss* — Solo D&D Web Application

**Project Type:** Creative Digital Project (University English Defense)  
**Target Timing:** ~6.5 minutes speaking + ~1.5 minutes live demo (**~8 minutes total**, safely under the 10-minute limit)  
**Deck:** [`dnd_project_presentation.pptx`](dnd_project_presentation.pptx) (**9 slides**) / [`dnd_project_presentation.pdf`](dnd_project_presentation.pdf)  
**Live App URL:** `http://222.167.252.197`

---

## Quick Pacing Overview

| Slide | Topic | Target Time | Rubric Focus |
| :--- | :--- | :--- | :--- |
| **Slide 1** | Title & Hook | 0:30 | Engagement & Opening |
| **Slide 2** | Problem & Relevance | 0:45 | Problem & Relevance |
| **Slide 3** | Goal & Concrete Objectives | 0:45 | Clear Goal & Objectives |
| **Slide 4** | Creative Concept & Uniqueness | 0:45 | Creative Concept |
| **Slide 5** | Aesthetic Design & UX | 0:45 | Design & Usability |
| **Slide 6** | Gameplay + **Live Demo** | 2:00 *(0:30 talk + 1:30 demo)* | Product Demo & Immersion |
| **Slide 7** | System Architecture | 0:50 | Technical Execution |
| **Slide 8** | Results vs. Objectives & Reflection | 0:45 | Results Alignment & Reflection |
| **Slide 9** | Future Roadmap & Closing | 0:35 | Vision & Q&A Transition |
| **Total** | **Speech + Demo** | **~7:40** | **Leaves 2+ min buffer** |

---

## Part 1: Full Spoken Script (Natural B1+/B2 English)

> **Coach's Delivery Notes:**
> - Speak slowly and pause for 1 second at every **`[PAUSE]`** mark. That gives the teacher time to process your ideas and read the slide.
> - Words in **bold** carry natural sentence stress.
> - Do NOT memorize word for word—use the flow naturally, and glance at the **Cue Cards (Part 2)** if you lose your place.

### [Slide 1 — Title & Hook] *(~0:30)*
Good morning, everyone. Today I am excited to present my creative digital project: **Chronicles of the Abyss** — an interactive solo **Dungeons & Dragons** web application.  
`[PAUSE]`  
Think about the last time you wanted to play a deep role-playing game, or practice English in a really fun way, without spending hours organizing five other people. That simple wish was the starting point for this project.  
Before we begin, if you want to explore the live app on your phone, you can scan this QR code — it is already running live in the cloud. Let's look at the problem I wanted to solve.

---

### [Slide 2 — The Problem & Why It Matters] *(~0:45)*
Classical tabletop D&D is amazing, **but** it comes with three real-world problems.  
First, **group scheduling**: getting four friends and a human Dungeon Master free at the same time often kills a campaign before it even starts.  
Second, **AI amnesia** in generic chatbots: if you try playing solo in a standard chat window, the AI quickly forgets your hero's stats, inventory, and story after a long conversation.  
And third, **passive English practice**: reading textbooks or drilling vocabulary feels boring, whereas interactive storytelling turns English into a living game.  
`[PAUSE]`  
So the relevance of this project is clear: it brings tabletop role-playing, structured game memory, and active English practice together in one browser tab.

---

### [Slide 3 — Goal & Concrete Objectives] *(~0:45)*
That brings me directly to my **project goal**: to build and deploy an accessible solo D&D web application where any user can sign in, forge a hero, and play a persistent bilingual campaign online.  
To reach this goal, I set **four concrete objectives** before writing code:  
- **First**, secure user accounts and a real database so character sheets and stories are never lost.  
- **Second**, a custom **AI Harness** — our own backend engine — that turns a language model into a consistent Dungeon Master.  
- **Third**, an atmospheric dark-fantasy interface in **English by default**, with instant switching to Russian for comparison or support.  
- **And fourth**, full cloud deployment so anyone can open the app right now on desktop or mobile.  
Let's see how this creative idea actually works for a player.

---

### [Slide 4 — Creative Concept & Uniqueness] *(~0:45)*
What makes *Chronicles of the Abyss* unique is the **complete four-step RPG loop**:  
You **sign in** to your private account, **pick or create** a hero in the Character Hub, jump into an **instant campaign**, and continue in a **persistent world** whenever you come back.  
`[PAUSE]`  
To avoid "blank page syndrome" for beginners, I designed **four handcrafted starter archetypes** — like the *Veteran Mercenary* or *Shadow Scout*. Every template pre-fills stats, starting gear, and a rich backstory in one click.  
At the same time, a clean **EN | RU** language toggle in the header lets players switch the entire interface smoothly without reloading the page.

---

### [Slide 5 — Aesthetic Design & User Experience] *(~0:45)*
For the **visual design**, I wanted it to feel like an obsidian stone tablet decorated with aged gold — not a bright spreadsheet.  
On the left, you can see the **Character Hub**, where each saved hero — like *Mordecai Ashborn* or *Garrick Ironscar* — appears as a collectible card with level, hit points, and armor class.  
On the right is the **Character Creator**. Players either pick a quick template or customize all six classic D&D attributes, and the interface calculates the **D&D 5e modifiers** live in real time — for example, Strength 16 automatically shows **+3**.  
And because many people read stories on the bus or in bed, the whole interface adapts cleanly to **mobile screens**, which brings us to live gameplay.

---

### [Slide 6 — Gameplay & Live Demo] *(~0:30 speech + ~1:30 live demo = ~2:00)*
In the **Game View**, your character sheet sits right next to the story stream, and on a phone it slides out neatly from a top summary bar.  
Instead of waiting ten seconds for a whole paragraph to appear, the AI Dungeon Master **streams every word live** into the dark chronicle log. And if you run multiple heroes, each character keeps their own completely separate campaign timeline.  
`[PAUSE]`  
Instead of just talking about it, let me show you **a quick live demo** right now!

> **[LIVE DEMO CHECKLIST — ~90 seconds, keep calm and narrate simply]:**
> 1. Switch to your browser tab open to `http://222.167.252.197` (already logged in to your prepared demo account so you don't waste time typing a password, OR show the Character Hub first).
> 2. Say: *"Here is my Character Hub running live on our server. Let's open my hero, Garrick Ironscar, or pick a template if needed."*
> 3. Click **Continue** on the hero card to open the **Game View**.
> 4. Point briefly at the left sidebar: *"On the left is Garrick's live character sheet — HP, Armor Class, and inventory. Notice the EN | RU toggle at the top."*
> 5. Type a short, vivid action in English, such as:  
>    **`"I light my torch, check the stone floor for traps, and listen carefully at the heavy iron door."`**
> 6. Press Send and wait 2–3 seconds while tokens stream live: *"Look how the Dungeon Master responds directly to my character's stats and asks for a specific check."*
> 7. *(Optional 5-second touch)* Briefly resize browser or mention mobile drawer, then switch right back to **Slide 7**.

As you just saw, that response was generated live using the hero's exact sheet and recent memory. Now let's briefly look **under the hood** at how it works.

---

### [Slide 7 — Under the Hood: System Architecture] *(~0:50)*
Behind that dark-fantasy interface is a clean **three-container architecture** packaged with Docker Compose on a Linux cloud server:  
Requests arrive at an **Nginx** reverse proxy, go to our **FastAPI** backend with the custom **AI Harness**, and persist inside **PostgreSQL** managed by Alembic migrations.  
Three engineering choices make this reliable:  
- **First, security**: passwords are hashed with **bcrypt**, and sessions use signed JWT tokens inside **HttpOnly** cookies so scripts cannot steal them.  
- **Second, zero-amnesia context**: on every turn, our AI Harness injects the hero's **full character sheet**, computed modifiers, and the last **16 messages** straight into the Dungeon Master prompt.  
- **Third, safe streaming**: responses stream via Server-Sent Events, and if a network call ever fails, the unfinished turn rolls back automatically so your story stays clean.

---

### [Slide 8 — Results vs. Objectives & Reflection] *(~0:45)*
Let's check our **final results against the four objectives** from Slide 3:  
- **Objective 1 — Accounts & Persistence:** Achieved. Users register securely, manage multiple heroes, and resume saved chats anytime.  
- **Objective 2 — Custom AI Harness:** Achieved. The Dungeon Master remembers full stats, equipment, and story context with live streaming.  
- **Objective 3 — Dark-Fantasy UX & i18n:** Achieved. We delivered a responsive obsidian-and-gold UI with instant English/Russian switching.  
- **Objective 4 — Live Deployment:** Achieved. The app runs publicly in Docker with PostgreSQL migrations.  
`[PAUSE]`  
Looking back on **what I learned**: building a custom AI Harness taught me that prompt engineering plus clean backend state beats raw chatbots every time; deploying to a real VPS taught me real-world Linux networking and container debugging; and writing the entire project in English really boosted my technical vocabulary.

---

### [Slide 9 — Future Roadmap & Questions] *(~0:35)*
The adventure doesn't stop here. In the **next version**, I plan to add three upgrades:  
- A **built-in interactive d20 dice roller** with animated checks directly inside chat;  
- **Dynamic sheet updates**, so when you take damage or pick up loot in the story, your HP and inventory update automatically;  
- And **custom campaign worlds**, allowing players to pick gothic horror, high magic, or custom lore modules.  
`[PAUSE]`  
Thank you very much for your attention! You can try the live app via this QR code, and I will be happy to answer any questions or test another action in the live demo.

---

## Part 2: Anti-Reading Cue Cards (*Карточки-опоры*)

> Print this page or keep it open on your phone/notes. Look at the **4–5 trigger words**, look at the **audience**, and speak naturally!

### Slide 1 — Hook & Title (`0:30`)
- **Chronicles of the Abyss** — interactive solo D&D web app *(«Хроники Бездны» — сольная веб-D&D)*
- **Hook:** Play deep RPG + practice English *without* gathering 5 friends *(играть без сбора группы)*
- **QR Code:** Point to QR — *"It is already live in the cloud"* *(показать на QR-код)*

### Slide 2 — Problem & Relevance (`0:45`)
- **Problem 1 — Group Scheduling:** 4 friends + DM hard to gather *(сложно собрать компанию)*
- **Problem 2 — AI Amnesia:** Normal chatbots forget stats & loot *(обычный ИИ забывает лист и вещи)*
- **Problem 3 — Passive Study:** Textbooks boring vs. living story *(скучные учебники vs живая история)*
- **Bridge:** Combining RPG + memory + English *(связка с целью)*

### Slide 3 — Goal & Objectives (`0:45`)
- **Goal:** Accessible solo D&D — sign in, forge hero, persistent bilingual campaign *(цель проекта)*
- **Obj 1:** Accounts + PostgreSQL persistence *(аккаунты и база данных)*
- **Obj 2:** Custom AI Harness = consistent DM *(наш движок-обвязка для ДМ)*
- **Obj 3:** Dark-fantasy UI + **EN | RU** toggle *(дизайн и два языка)*
- **Obj 4:** Live cloud deployment *(деплой в облако)*

### Slide 4 — Creative Concept (`0:45`)
- **4-Step Loop:** Sign In -> Pick/Create Hero -> Instant Campaign -> Persistent World *(4 шага цикла)*
- **4 Archetypes:** Mercenary, Scout, Mage, Ranger — fight "blank page syndrome" *(4 готовых шаблона)*
- **Bilingual Toggle:** Instant **EN | RU** switch without reload *(мгновенное переключение без перезагрузки)*

### Slide 5 — Design & UX (`0:45`)
- **Palette:** Obsidian & aged gold, not a spreadsheet *(обсидиан и состаренное золото)*
- **Left — Hub:** Saved hero cards (HP, AC, Level) *(Хаб героев с карточками)*
- **Right — Creator:** 6 attributes + **live 5e modifiers** (`16 -> +3`) *(авторасчёт модификаторов)*
- **Mobile Ready:** Comfortable layout on phones *(адаптив под телефон)*

### Slide 6 — Gameplay + LIVE DEMO (`2:00`)
- **Left Sheet + Live Stream:** Tokens appear word-by-word *(лист слева + потоковый текст)*
- **Isolated Timelines:** Each hero has own story *(своя история у каждого героя)*
- **DEMO:** Open `222.167.252.197` -> Continue Garrick -> Type torch/trap check -> Show DM response *(живое демо)*

### Slide 7 — System Architecture (`0:50`)
- **3 Containers (Docker Compose):** Nginx -> FastAPI + AI Harness -> PostgreSQL + Alembic *(3 контейнера)*
- **Security:** `bcrypt` passwords + `HttpOnly` JWT cookies *(безопасность паролей и кук)*
- **Zero Amnesia:** Inject full sheet + modifiers + **last 16 messages** *(лист + 16 сообщений)*
- **Safe SSE:** Streaming + auto rollback on network error *(откат при сбое)*

### Slide 8 — Results & Reflection (`0:45`)
- **4 Green Checkmarks:** Every objective from Slide 3 completed *(все 4 цели выполнены)*
- **Learned 1:** Custom harness + DB state > plain chat *(обвязка + БД лучше простого чата)*
- **Learned 2:** Real VPS deployment & container networking *(реальный деплой и Linux-сети)*
- **Learned 3:** Active technical English practice *(практика технического английского)*

### Slide 9 — Future Roadmap & Close (`0:35`)
- **1. Dice Engine:** Interactive d20 rolls in chat *(встроенный бросок d20)*
- **2. Dynamic Sheet:** Auto-update HP & loot from story *(автообновление HP и лута)*
- **3. Custom Worlds:** Gothic, high magic, custom lore *(свои миры кампаний)*
- **Close:** *"Thank you! Happy to answer questions."* *(спасибо и вопросы)*

---

## Part 3: Pronunciation & Translation Cheat Sheet

| Word / Term | Stress & Russian Phonetics | Translation (RU) |
| :--- | :--- | :--- |
| **Chronicles** | **КРО**-никлз | Хроники |
| **Abyss** | э-**БИС** | Бездна |
| **Dungeon** | **ДАН**-джен *(NOT «дунгеон»!)* | Подземелье |
| **Campaign** | кэм-**ПЕЙН** *(«g» не читается!)* | Кампания / приключение |
| **Persistent** | пёр-**СИС**-тэнт | Постоянный / сохраняемый |
| **Architecture** | **АР**-ки-тек-чер *(через «К»!)* | Архитектура |
| **Authentication** | о-тен-ти-**КЕЙ**-шен | Аутентификация (вход) |
| **Deployment** | ди-**ПЛОЙ**-мент | Развёртывание (деплой) |
| **Streaming** | **СТРИ**-минг | Потоковая передача |
| **Modifier** | **МО**-ди-фай-ер | Модификатор (бонус стата) |
| **Immersion** | и-**МЁР**-шен | Погружение |
| **Aesthetic** | эс-**ТЕ**-тик | Эстетика / эстетический |
| **Archetype** | **АР**-ки-тайп *(через «К»!)* | Архетип / шаблон героя |
| **Inventory** | **ИН**-вен-то-ри *(ударение на 1-й слог)* | Инвентарь |
| **Backstory** | **БЭК**-сто-ри | Предыстория |
| **Container** | кон-**ТЕЙ**-нер | Контейнер |
| **Migration** | май-**ГРЕЙ**-шен | Миграция (базы данных) |
| **Harness** | **ХАР**-нес | Обвязка / движок-прослойка |
| **Tavern** | **ТЭ**-верн | Таверна |
| **Mercenary** | **МЁР**-се-не-ри | Наёмник |
| **Rogue** | **РОУГ** *(один слог!)* | Плут / разбойник |
| **Initiative** | и-**НИ**-ше-тив | Инициатива (порядок хода) |
| **Obsidian** | об-**СИ**-ди-эн | Обсидиан |
| **Bilingual** | бай-**ЛИНГ**-гуэл | Двуязычный |

---

## Part 4: 5-Minute Q&A Prep (10 Realistic Questions)

> Keep answers to **2–3 clear sentences**. You don't need huge lectures — short, confident answers score highest in an English class!

### 1. *"Why did you build a whole website instead of just writing a prompt in a normal AI chat?"*
> Normal chatbots forget your hero's stats, hit points, and items as soon as the conversation gets long. In our app, a real PostgreSQL database stores your structured character sheet, and our custom **AI Harness** injects your exact numbers and the last **16 messages** into every single turn. That gives you true persistence and consistent game rules.

### 2. *"Who is the target audience for this project?"*
> It is designed for two groups: first, tabletop RPG fans who cannot easily gather a group of four or five friends every week, and second, English learners like university students who want to practice active reading and creative writing through an engaging story instead of dry exercises.

### 3. *"What was the hardest part of building or deploying this application?"*
> The trickiest part was combining real-time text streaming with a reliable database state inside Docker. We had to configure **Nginx** with proxy buffering turned off so tokens appear word-by-word cleanly, and build automatic rollback logic in **FastAPI** so a failed AI call never leaves broken turns in the chat history.

### 4. *"How do you keep user accounts and data safe?"*
> Every password is hashed with **bcrypt** before it ever touches the database, so plain passwords are never stored. User sessions use signed **JWT** tokens inside **HttpOnly** cookies, and the frontend builds chat messages safely as plain text nodes to protect against XSS attacks.

### 5. *"How does the AI Dungeon Master avoid breaking character or forgetting the story?"*
> Our backend **AI Harness** builds a dynamic system prompt right before every response. It sends the Dungeon Master your hero's name, race, class, computed D&D modifiers, current inventory, backstory, and the last **16 messages** of dialogue, so every scene respects who your character actually is.

### 6. *"Can people really play in Russian too, or is it only in English?"*
> Yes, it is fully bilingual! The app opens in English by default to encourage practice, and there is a one-click **EN | RU** button in the top header that switches all buttons, menus, and starter templates between English and Russian instantly, saving your choice in the browser.

### 7. *"Why didn't you use a big frontend framework like React or Vue?"*
> I chose clean **Vanilla HTML, CSS, and JavaScript** on purpose to keep the interface super fast, lightweight, and easy to maintain without heavy build pipelines. Even with zero external UI frameworks, it supports real-time streaming, live stat calculations, and a responsive mobile drawer.

### 8. *"Does the app actually roll dice right now, or how do checks work?"*
> Right now, the Dungeon Master describes challenges and asks your character for specific D&D checks — like a **DC 13 Perception check** — using the real modifiers on your sheet. Adding an interactive **d20 dice roller** button right inside the chat bar is the very first feature on my Phase 2 roadmap!

### 9. *"How did working on this project help your English?"*
> Designing an English-first user interface, writing fantasy starter archetypes, and drafting technical documentation pushed me to use both creative storytelling words and real software engineering vocabulary. Playing test campaigns in English also feels much more natural than reading grammar drills.

### 10. *"What would you improve next if you had another month?"*
> Besides the interactive **d20 dice engine**, I would connect automatic character-sheet updates so combat damage and newly found loot sync straight into PostgreSQL, and add selectable campaign worlds — like gothic horror or high fantasy — so players can customize the setting before they begin.
