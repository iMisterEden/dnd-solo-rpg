from typing import Literal

from app.schemas.character import CharacterStats, CharacterTemplateOut

STARTER_TEMPLATES_BY_LANG: dict[Literal["en", "ru"], list[CharacterTemplateOut]] = {
    "en": [
        CharacterTemplateOut(
            template_id="mercenary-veteran",
            title="Veteran Mercenary",
            tagline="Fighter • Human • Scarred front-line sellsword",
            name="Garrick Ironscar",
            race="Human",
            char_class="Fighter",
            level=1,
            hp=13,
            max_hp=13,
            ac=18,
            stats=CharacterStats(str=16, dex=12, con=16, int=9, wis=11, cha=10),
            inventory=[
                "Longsword",
                "Cracked Heater Shield",
                "Chainmail",
                "Travel Rations (3 days)",
                "Tinderbox",
            ],
            current_location="The Broken Blade Tavern on the Ash Road",
            backstory=(
                "Ten years in border mercenary companies along the Rift left Garrick with a jagged "
                "facial scar and the habit of sleeping with one hand on his hilt. After his captain "
                "fell in a midnight ambush, he seeks honest coin—and the traitor who sold out his company."
            ),
        ),
        CharacterTemplateOut(
            template_id="shadow-scout",
            title="Shadow Scout",
            tagline="Rogue • Half-Elf • Exiled informant of the alleys",
            name="Vesper Nightshade",
            race="Half-Elf",
            char_class="Rogue",
            level=1,
            hp=10,
            max_hp=10,
            ac=14,
            stats=CharacterStats(str=8, dex=17, con=12, int=14, wis=12, cha=13),
            inventory=[
                "Twin Daggers",
                "Thieves' Tools",
                "Leather Armor",
                "Dark Hooded Cloak",
                "Vial of Bitter Venom",
            ],
            current_location="Lower Docks of Ravenhaven Port",
            backstory=(
                "Once an informant for the Shadow Guild, Vesper fled the capital after a botched heist "
                "inside the Inquisition vaults. Her name now hangs on bounty boards, leaving the cursed "
                "borderlands as her only refuge."
            ),
        ),
        CharacterTemplateOut(
            template_id="disgraced-mage",
            title="Disgraced Mage",
            tagline="Wizard • Tiefling • Seeker of forbidden lore",
            name="Mordecai Ashborn",
            race="Tiefling",
            char_class="Wizard",
            level=1,
            hp=8,
            max_hp=8,
            ac=12,
            stats=CharacterStats(str=8, dex=13, con=12, int=17, wis=14, cha=11),
            inventory=[
                "Charred Ashwood Quarterstaff",
                "Ironbound Grimoire",
                "Arcane Crystal Focus",
                "Ritual Candles & Chalk",
                "Vial of Black Ink",
            ],
            current_location="Ruined Observatory atop Blackcrag Cliff",
            backstory=(
                "Expelled from the Collegium Arcanum for unsealing forbidden Abyssal chronicles, Mordecai "
                "escaped with only a scorched grimoire and dread knowledge of a waking rift. Villagers recoil "
                "from his horns and brimstone scent, yet without his spells few will survive the coming winter."
            ),
        ),
        CharacterTemplateOut(
            template_id="border-ranger",
            title="Border Ranger",
            tagline="Ranger • Dwarf • Stalker of the cursed woods",
            name="Torin Stonepath",
            race="Dwarf",
            char_class="Ranger",
            level=1,
            hp=12,
            max_hp=12,
            ac=14,
            stats=CharacterStats(str=12, dex=15, con=14, int=10, wis=16, cha=8),
            inventory=[
                "Shortbow",
                "Quiver of Arrows (20)",
                "Hunting Knife",
                "Oil Lantern",
                "Wolf Trap & Weathered Cloak",
            ],
            current_location="Edge of Rotwood Forest near the Old Watchpost",
            backstory=(
                "A warden of the frontier trails who survived the dark blight that claimed his clan in the "
                "foothills. Torin tracks beasts crawling out of the cursed timberland and can read an ambush "
                "an hour ahead from a single drop of black blood on bark."
            ),
        ),
    ],
    "ru": [
        CharacterTemplateOut(
            template_id="mercenary-veteran",
            title="Наёмник-ветеран",
            tagline="Воин • Человек • Закалённый боец первой линии",
            name="Гаррик Железный Шрам",
            race="Человек",
            char_class="Воин",
            level=1,
            hp=13,
            max_hp=13,
            ac=18,
            stats=CharacterStats(str=16, dex=12, con=16, int=9, wis=11, cha=10),
            inventory=[
                "Длинный меч",
                "Щит с трещиной",
                "Кольчуга",
                "Дорожный паёк (3 дня)",
                "Огниво",
            ],
            current_location="Трактир «Сломанный Клинок» у Пепельного тракта",
            backstory=(
                "Десять лет в наёмных отрядах на границах Разлома оставили на лице Гаррика "
                "глубокий рубец и привычку спать с рукой на эфесе. После гибели капитана в "
                "ночной засаде он ищет не славы, а честной платы — и того, кто продал их роту."
            ),
        ),
        CharacterTemplateOut(
            template_id="shadow-scout",
            title="Теневой лазутчик",
            tagline="Плут • Полуэльф • Изгнанник столичных трущоб",
            name="Веспер Ночная Тень",
            race="Полуэльф",
            char_class="Плут",
            level=1,
            hp=10,
            max_hp=10,
            ac=14,
            stats=CharacterStats(str=8, dex=17, con=12, int=14, wis=12, cha=13),
            inventory=[
                "Парные кинжалы",
                "Набор воровских отмычек",
                "Кожаный доспех",
                "Тёмный плащ с капюшоном",
                "Флакон с едким зельем",
            ],
            current_location="Нижний ярус порта Вороньей Гавани",
            backstory=(
                "Бывший информатор гильдии теней, Веспер бежала из столицы после провала "
                "кражи в архиве инквизиции. Её имя висит на столбах розыска, а единственный "
                "шанс выжить — исчезнуть в глуши проклятых земель."
            ),
        ),
        CharacterTemplateOut(
            template_id="disgraced-mage",
            title="Опальный чародей",
            tagline="Волшебник • Тифлинг • Охотник за запретным знанием",
            name="Мордекай Пепельный",
            race="Тифлинг",
            char_class="Волшебник",
            level=1,
            hp=8,
            max_hp=8,
            ac=12,
            stats=CharacterStats(str=8, dex=13, con=12, int=17, wis=14, cha=11),
            inventory=[
                "Посох из обожжённого ясеня",
                "Гримуар в железном переплёте",
                "Кристалл магической фокусировки",
                "Набор свечей и ритуального мела",
                "Склянка с чёрными чернилами",
            ],
            current_location="Разрушенная обсерватория на Чёрном утёсе",
            backstory=(
                "Изгнанный из Коллегии Арканум за вскрытие запретных хроник о Бездне, "
                "Мордекай унёс лишь обгоревший гримуар и знание о пробуждающемся разломе. "
                "Люди шарахаются от его рогов и запаха серы, но без его магии им не дожить до весны."
            ),
        ),
        CharacterTemplateOut(
            template_id="border-ranger",
            title="Пограничный следопыт",
            tagline="Следопыт • Дварф • Охотник на тварей Проклятого леса",
            name="Торин Камнеход",
            race="Дварф",
            char_class="Следопыт",
            level=1,
            hp=12,
            max_hp=12,
            ac=14,
            stats=CharacterStats(str=12, dex=15, con=14, int=10, wis=16, cha=8),
            inventory=[
                "Короткий лук",
                "Колчан со стрелами (20 шт.)",
                "Охотничий нож",
                "Масляный фонарь",
                "Волчий капкан и плащ",
            ],
            current_location="Опушка Гнилого Бора у старой заставы",
            backstory=(
                "Хранитель пограничных троп, переживший тёмный мор, что выкосил его род в "
                "предгорьях. Торин выслеживает тварей, выползающих из проклятых чащ, и по "
                "капле чёрной крови на коре читает чужую смерть за час до засады."
            ),
        ),
    ],
}


def get_starter_templates(lang: Literal["en", "ru"] = "en") -> list[CharacterTemplateOut]:
    """Return dark-fantasy D&D 5e starter templates for the requested language."""
    return STARTER_TEMPLATES_BY_LANG.get(lang, STARTER_TEMPLATES_BY_LANG["en"])
