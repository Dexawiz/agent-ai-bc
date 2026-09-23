# Bakalárska práca Nazar Popovych

Tento repozitár slúži na vývoj a verzovanie zdrojového kódu bakalárskej práce.

Pred začiatkom práce si, prosím, prejdi základné pokyny uvedené nižšie. Dôležitou súčasťou práce na projekte je správne používanie systému Git a dodržiavanie dohodnutého Git workflow.

---

## Začíname

### 1. Naklonovanie repozitára

Repozitár si najskôr naklonuj do svojho počítača:

```bash
git clone https://gitlab.science.upjs.sk/studentske-projekty/bakalarske-prace/nazar-popovych.git
```

Následne prejdi do adresára projektu:

```bash
cd nazar-popovych
```

Aktuálny stav repozitára môžeš kedykoľvek skontrolovať pomocou:

```bash
git status
```

Pred začiatkom novej práce je vhodné skontrolovať, že máš aktuálnu verziu hlavnej vetvy:

```bash
git switch main
git pull
```

> **Dôležité:** Nové zmeny sa nevyvíjajú priamo vo vetve `main`. Pre každú samostatnú úlohu alebo funkcionalitu sa vytvára nová branch. Podrobný postup je popísaný v dokumente [`docs/git-workflow.md`](docs/git-workflow.md).

---

## Python prostredie a dependencies – `uv`

Na správu Python prostredia a dependencies používame v projekte nástroj [`uv`](https://docs.astral.sh/uv/).

Po naklonovaní repozitára alebo po stiahnutí zmien, ktoré upravujú dependencies projektu, synchronizuj lokálne prostredie pomocou:

```bash
uv sync
```

Na spúšťanie projektu a nástrojov preferujeme:

```bash
uv run <command>
```

Napríklad:

```bash
uv run python main.py
```

Nové dependencies pridávaj pomocou:

```bash
uv add <package>
```

Development dependencies:

```bash
uv add --dev <package>
```

Dependency odstrániš pomocou:

```bash
uv remove <package>
```

### Základné pravidlá

* dependencies projektu spravujeme pomocou `uv`, nie pomocou `pip install`,
* `pyproject.toml` commitujeme do Git repozitára,
* `uv.lock` commitujeme do Git repozitára a neupravujeme ho manuálne,
* lokálne virtuálne prostredie `.venv/` necommitujeme,
* na spúšťanie príkazov preferujeme `uv run`.

Podrobný spôsob práce s `uv` v rámci tohto projektu je popísaný v dokumente:

### [`docs/uv-workflow.md`](docs/uv-workflow.md)

Technické detaily, možnosti konfigurácie a ďalšie funkcie nástroja `uv` nájdeš v oficiálnej dokumentácii:

**uv – oficiálna dokumentácia:**  
https://docs.astral.sh/uv/

**Inštalácia uv:**  
https://docs.astral.sh/uv/getting-started/installation/

---

## Git a GitLab

Pri práci na projekte budeme používať **Git** na verzovanie zdrojového kódu a **GitLab** na zdieľanie repozitára a spoluprácu.

Pred začiatkom vývoja je potrebné rozumieť základnému Git workflow.

Mal by si vedieť:

* aký je rozdiel medzi lokálnym a vzdialeným (*remote*) repozitárom,
* naklonovať existujúci repozitár,
* skontrolovať aktuálny stav repozitára,
* stiahnuť najnovšie zmeny,
* vytvárať a prepínať sa medzi branchami,
* pripraviť zmeny na commit,
* vytvoriť commit,
* odoslať svoju branch do vzdialeného repozitára,
* pracovať s Merge Requestom,
* základný princíp kontroly a mergovania zmien do vetvy `main`.

Medzi základné príkazy, s ktorými by si mal vedieť pracovať, patria:

```bash
git clone
git status
git pull
git branch
git switch
git add
git commit
git push
git log
git diff
```

Nie je potrebné naučiť sa všetky Git príkazy naspamäť. Dôležité je najmä **pochopiť princíp práce s Gitom a vedieť, ktorý príkaz použiť v konkrétnej situácii**.

---

## Odporúčané materiály

Pred začiatkom práce na projekte si prejdi nasledujúce dva krátke kurzy.

### 1. Introduction to Git

**GitHub Skills – Introduction to Git**

https://github.com/skills/introduction-to-git

Kurz je určený pre začiatočníkov a vysvetľuje základné princípy práce s Gitom, napríklad:

* repozitáre,
* konfiguráciu Gitu,
* commity,
* históriu projektu,
* porovnávanie zmien,
* branches,
* základné princípy spolupráce.

Kurz používa Git cez **command line (CLI)** a Visual Studio Code.

---

### 2. Introduction to GitHub

**GitHub Skills – Introduction to GitHub**

https://github.com/skills/introduction-to-github

Tento kurz sa sústreďuje najmä na workflow pri spoločnom vývoji:

1. vytvorenie branche,
2. vykonanie zmien,
3. vytvorenie commitu,
4. odoslanie zmien,
5. vytvorenie Pull Requestu,
6. kontrolu zmien,
7. merge.

> **Poznámka:** Kurz používa GitHub, kde sa používa pojem **Pull Request**. V tomto projekte používame GitLab, kde sa rovnaký koncept označuje ako **Merge Request**.

Princíp práce je však veľmi podobný.

---

## Git Cheat Sheet

Nie je potrebné pamätať si všetky Git príkazy.

Pri práci môžeš používať stručný prehľad najčastejšie používaných príkazov:

### Atlassian Git Cheat Sheet

https://www.atlassian.com/git/tutorials/atlassian-git-cheatsheet

Obsahuje prehľad príkazov pre:

* vytvorenie a klonovanie repozitára,
* prácu so zmenami,
* commity,
* branches,
* vzdialené repozitáre,
* históriu,
* základné možnosti vrátenia zmien.

Ako doplnkový materiál môžeš použiť aj:

### GitHub Git Cheat Sheet

https://docs.github.com/en/get-started/git-basics/git-cheatsheet

---

## Workflow projektu

Samotná znalosť Git príkazov nestačí. Pri práci na projekte budeme dodržiavať jednotný spôsob práce.

Základný princíp je:

```text
main
  │
  └── nová branch
         │
         ├── development
         ├── testovanie
         ├── commit
         └── push
                │
                └── Merge Request
                       │
                       ├── kontrola zmien
                       ├── prípadné opravy
                       └── merge do main
```

### Základné pravidlo

> **Zmeny nevykonávame priamo vo vetve `main`.**

Pre každú samostatnú úlohu, novú funkcionalitu alebo opravu sa vytvára vlastná branch. Zmena sa do `main` dostane až po dokončení práce a kontrole prostredníctvom **Merge Requestu**.

Podrobné pravidlá týkajúce sa:

* práce s branchami,
* pomenovania branchí,
* vytvárania commitov,
* pomenovania commitov,
* Merge Requestov,
* práce s vetvou `main`,
* používania `.gitignore`,
* citlivých údajov a konfiguračných súborov,

sú uvedené v samostatnom dokumente:

### [`docs/git-workflow.md`](docs/git-workflow.md)

Tento dokument si prečítaj **pred vykonaním prvých zmien v projekte**.

---