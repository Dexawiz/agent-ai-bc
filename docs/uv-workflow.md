# `uv` workflow projektu

Tento dokument definuje spôsob práce s nástrojom [`uv`](https://docs.astral.sh/uv/) v rámci projektu.

Cieľom nie je nahradiť oficiálnu dokumentáciu `uv`, ale stanoviť **jednotný spôsob správy Python prostredia a dependencies**, ktorý budeme v projekte používať.

Základný workflow je:

```text
clone / pull projektu
        │
        ▼
     uv sync
        │
        ▼
vývoj a spúšťanie cez uv run
        │
        ├── nová dependency    → uv add
        └── odstránenie        → uv remove
        │
        ▼
commit pyproject.toml + uv.lock
```

> **Základné pravidlo:** Dependencies projektu spravujeme pomocou `uv`. Nepoužívame `pip install` ani manuálne neupravujeme virtuálne prostredie.

---

<details>
<summary>

## 1. Čo v projekte spravuje `uv`

</summary>

`uv` používame ako hlavný nástroj na správu Python projektu. Zabezpečuje najmä:

- vytvorenie a správu virtuálneho prostredia,
- správu dependencies,
- synchronizáciu prostredia medzi vývojármi,
- vytvorenie a aktualizáciu lockfile,
- spúšťanie príkazov v správnom projektovom prostredí,
- podľa potreby aj správu verzie Pythonu.

Pri práci s `uv` sa najčastejšie stretneme s týmito súbormi:

```text
pyproject.toml
uv.lock
.python-version
.venv/
```

### `pyproject.toml`

`pyproject.toml` je hlavný konfiguračný súbor Python projektu.

Obsahuje napríklad:

- základné informácie o projekte,
- požadovanú verziu Pythonu,
- dependencies projektu,
- prípadnú konfiguráciu ďalších nástrojov.

Dependencies, ktoré pridáme pomocou `uv add`, sa zapisujú práve do tohto súboru.

### `uv.lock`

`uv.lock` obsahuje presne vyriešené verzie dependencies projektu.

Vďaka nemu môžu rôzni vývojári vytvoriť konzistentné prostredie s rovnakými verziami balíkov.

> `uv.lock` **commitujeme do Git repozitára** a neupravujeme ho manuálne.

Jeho vytvorenie a aktualizáciu nechávame na `uv`.

### `.python-version`

Ak projekt používa `.python-version`, súbor určuje preferovanú verziu Pythonu pre daný projekt.

Napríklad:

```text
3.12
```

Ak je súčasťou projektu, **commitujeme ho do repozitára**.

### `.venv/`

`.venv/` je lokálne virtuálne prostredie projektu.

Obsahuje nainštalovaný Python a dependencies potrebné na lokálne spustenie projektu.

Tento adresár:

```text
.venv/
```

**necommitujeme do Git repozitára**.

Každý vývojár si ho vytvorí lokálne pomocou `uv`.

</details>

---

<details>
<summary>

## 2. Prvé spustenie projektu po `git clone`

</summary>

Po naklonovaní projektu:

```bash
git clone <repository-url>
cd <project-directory>
```

najskôr synchronizujeme Python prostredie:

```bash
uv sync
```

`uv sync` podľa konfigurácie projektu a `uv.lock` vytvorí alebo aktualizuje lokálne `.venv` a nainštaluje potrebné dependencies.

Rovnaký príkaz je vhodné použiť aj v prípade, že po `git pull` pribudli alebo sa zmenili dependencies:

```bash
git pull
uv sync
```

Ak `uv` ešte nie je na počítači nainštalované, postupuj podľa oficiálneho návodu:

[Installing uv](https://docs.astral.sh/uv/getting-started/installation/)

</details>

---

<details>
<summary>

## 3. Pridávanie a odstraňovanie dependencies

</summary>

Nové dependencies nepridávame pomocou:

```bash
pip install <package>
```

ani pomocou:

```bash
uv pip install <package>
```

Pre dependencies, ktoré sú súčasťou projektu, používame:

```bash
uv add <package>
```

Napríklad:

```bash
uv add requests
```

`uv` následne automaticky aktualizuje:

```text
pyproject.toml
uv.lock
.venv/
```

Ak dependency potrebuje iba vývojové prostredie, napríklad testovací alebo lintovací nástroj, pridáme ju ako development dependency:

```bash
uv add --dev pytest
```

alebo:

```bash
uv add --dev ruff
```

Dependency odstránime pomocou:

```bash
uv remove <package>
```

Napríklad:

```bash
uv remove requests
```

### Commitovanie zmien dependencies

Ak pomocou `uv add` alebo `uv remove` zmeníme dependencies projektu, spravidla sa zmenia minimálne:

```text
pyproject.toml
uv.lock
```

Oba súbory patria k jednej logickej zmene a **commitujeme ich spolu**.

Napríklad:

```bash
git add pyproject.toml uv.lock
git commit -m "chore: add requests dependency"
```

Takto sa zmena dependency dostane nielen do nášho lokálneho prostredia, ale stane sa súčasťou definície projektu.

Viac informácií:

[Managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/)

</details>

---

<details>
<summary>

## 4. Spúšťanie projektu a nástrojov

</summary>

Pri práci na projekte preferujeme spúšťanie príkazov cez:

```bash
uv run <command>
```

Napríklad:

```bash
uv run python main.py
```

alebo:

```bash
uv run pytest
```

prípadne:

```bash
uv run ruff check .
```

`uv run` zabezpečí, že sa príkaz spustí v prostredí projektu s dependencies definovanými pre daný projekt.

Nie je preto potrebné pred každým použitím projektu manuálne aktivovať `.venv`.

Manuálna aktivácia virtuálneho prostredia je možná, ale v našom workflow **preferujeme `uv run`**, pretože je jednoznačné, v akom prostredí sa príkaz spúšťa.

Viac informácií:

[Running commands in projects](https://docs.astral.sh/uv/concepts/projects/run/)

</details>

---

<details>
<summary>

## 5. Pravidlá projektu

</summary>

Pri práci s `uv` dodržiavame nasledujúce pravidlá.

### Dependencies spravujeme cez `uv`

Pre projektové dependencies používame:

```bash
uv add <package>
uv remove <package>
```

Nepoužívame:

```bash
pip install <package>
```

ani manuálne neupravujeme obsah `.venv`.

---

### `pyproject.toml` commitujeme

`pyproject.toml` je súčasť definície projektu a musí byť uložený v Git repozitári.

---

### `uv.lock` commitujeme

`uv.lock` zabezpečuje reprodukovateľné prostredie medzi jednotlivými vývojármi.

Preto je súčasťou Git repozitára.

> `uv.lock` neupravujeme manuálne. Jeho obsah spravuje `uv`.

---

### `.python-version` commitujeme, ak ho projekt používa

Ak projekt definuje konkrétnu Python verziu pomocou:

```text
.python-version
```

súbor je súčasťou projektu a commitujeme ho.

---

### `.venv/` necommitujeme

Virtuálne prostredie je lokálne a môže byť kedykoľvek znovu vytvorené pomocou:

```bash
uv sync
```

Preto musí byť `.venv/` ignorované Gitom:

```gitignore
.venv/
```

---

### Dependencies nemeníme iba lokálne

Ak projekt potrebuje nový balík, nestačí ho mať nainštalovaný iba na vlastnom počítači.

Namiesto lokálnej inštalácie:

```bash
pip install requests
```

použijeme:

```bash
uv add requests
```

Tak sa dependency zapíše do projektu a po:

```bash
uv sync
```

ju získajú aj ostatní vývojári.

---

### Zmeny dependencies robíme zámerne

`uv.lock` nemažeme ani neregenerujeme bez dôvodu iba preto, aby sme vyriešili lokálny problém.

Ak chceme dependencies aktualizovať na novšie verzie, ide o samostatnú a zámernú zmenu projektu.

</details>

---

<details open>
<summary>

## 6. Workflow v skratke

</summary>

### Po prvom naklonovaní projektu

```bash
git clone <repository-url>
cd <project-directory>
uv sync
```

### Po aktualizácii projektu

```bash
git pull
uv sync
```

### Pridanie dependency

```bash
uv add <package>
```

### Pridanie development dependency

```bash
uv add --dev <package>
```

### Odstránenie dependency

```bash
uv remove <package>
```

### Spustenie projektu alebo nástroja

```bash
uv run <command>
```

### Po zmene dependencies

```bash
git status
git add pyproject.toml uv.lock
git commit -m "chore: update project dependencies"
```

Najdôležitejšie pravidlá sú:

> **Dependencies projektu spravujeme cez `uv`, nie cez `pip install`.**

> **`pyproject.toml` a `uv.lock` commitujeme.**

> **`.venv/` necommitujeme.**

> **`uv.lock` neupravujeme manuálne.**

> **Na spúšťanie príkazov preferujeme `uv run`.**

</details>

---

## Ďalšie informácie

Tento dokument popisuje workflow, ktorý používame v tomto projekte. Detailné informácie o jednotlivých možnostiach `uv`, jeho konfigurácii a pokročilých funkciách nájdeš v oficiálnej dokumentácii:

- [uv – oficiálna dokumentácia](https://docs.astral.sh/uv/)
- [Working on projects](https://docs.astral.sh/uv/guides/projects/)
- [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/)
- [Managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/)
- [Running commands](https://docs.astral.sh/uv/concepts/projects/run/)
