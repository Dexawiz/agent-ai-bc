# Git workflow projektu

Tento dokument definuje spôsob práce s Gitom a GitLabom v rámci projektu.

Cieľom nie je popísať všetky možnosti Gitu, ale stanoviť jednoduchý a konzistentný workflow, ktorý budeme pri vývoji používať.

Základný princíp práce je:

```text
main
  │
  └── nová branch
         │
         ├── development
         ├── testovanie
         ├── commit(y)
         └── push
                │
                └── Merge Request
                       │
                       ├── kontrola zmien
                       ├── prípadné opravy
                       └── merge do main
```

---

<details>
<summary>

# 1. Vetva `main`

</summary>

Vetva `main` predstavuje hlavnú a stabilnú verziu projektu.

Do `main` preto **nevykonávame zmeny priamo**.

To znamená, že nový vývoj nezačíname takto:

```bash
git switch main

# úprava zdrojového kódu

git add .
git commit -m "..."
git push
```

Namiesto toho pre každú novú funkcionalitu, opravu alebo inú samostatnú úlohu vytvoríme vlastnú branch.

> **Pravidlo:** `main` by mal vždy obsahovať funkčnú a skontrolovanú verziu projektu.

Zmeny sa do `main` dostávajú prostredníctvom **Merge Requestu** až po dokončení a kontrole práce.

</details>

---

<details>
<summary>

# 2. Práca s branchami

</summary>

## Čo je branch?

Branch (vetva) predstavuje samostatnú vývojovú líniu projektu.

Umožňuje pracovať na novej funkcionalite alebo oprave bez toho, aby sme počas vývoja menili stabilnú verziu projektu vo vetve `main`.

Predstavme si napríklad, že aktuálny projekt vyzerá takto:

```text
main
A ─── B ─── C
```

Potrebujeme pridať prihlasovanie používateľov.

Namiesto práce priamo na `main` vytvoríme novú branch:

```text
main
A ─── B ─── C
             \
              D ─── E
              feature/user-login
```

Commity `D` a `E` zatiaľ existujú iba v branche `feature/user-login`.

Vetva `main` zostáva nezmenená.

Až keď je funkcionalita dokončená, otestovaná a skontrolovaná, vytvoríme Merge Request a zmeny začleníme do `main`.

---

## Vytvorenie novej branche

Pred vytvorením novej branche sa najskôr prepneme na `main`:

```bash
git switch main
```

Stiahneme aktuálne zmeny:

```bash
git pull
```

A až následne vytvoríme novú branch:

```bash
git switch -c feature/user-login
```

Parameter `-c` znamená, že Git:

1. vytvorí novú branch,
2. okamžite sa na ňu prepne.

Aktuálnu branch a stav repozitára môžeme skontrolovať:

```bash
git status
```

alebo:

```bash
git branch
```

---

## Jedna branch = jedna úloha

Branch by mala riešiť **jednu konkrétnu úlohu alebo funkcionalitu**.

Napríklad:

```text
feature/user-login
feature/image-upload
fix/login-validation
docs/update-readme
```

Nie je vhodné vytvoriť jednu branch, v ktorej sa súčasne:

* implementuje prihlasovanie,
* prerába databáza,
* mení používateľské rozhranie,
* opravuje nesúvisiaca chyba,
* aktualizuje dokumentácia.

Takáto branch sa neskôr ťažko kontroluje, testuje a merguje.

---

## Pomenovanie branchí

Názov branche by mal stručne hovoriť, **na čom sa v nej pracuje**.

Používame jednoduchý formát:

```text
<typ>/<kratky-popis>
```

### Nová funkcionalita

```text
feature/user-login
feature/image-upload
feature/product-search
```

### Oprava chyby

```text
fix/login-validation
fix/image-loading
fix/incorrect-response
```

### Dokumentácia

```text
docs/update-readme
docs/add-installation-guide
```

### Refaktoring

```text
refactor/database-service
refactor/api-client
```

Preferujeme:

```text
feature/user-authentication
```

namiesto názvov ako:

```text
new
test
branch1
martin
changes
final
```

Názov branche nemusí byť dlhý, ale malo by byť zrejmé, **čo sa v nej rieši**.

---

## `git switch` a `git checkout`

Na prácu s branchami budeme preferovať modernejší príkaz:

```bash
git switch
```

Prepnutie na existujúcu branch:

```bash
git switch main
```

Vytvorenie novej branche a prepnutie na ňu:

```bash
git switch -c feature/user-login
```

V starších projektoch a návodoch sa často používa:

```bash
git checkout main
```

a:

```bash
git checkout -b feature/user-login
```

Tieto príkazy sú stále podporované.

`git checkout` je však všeobecnejší príkaz, ktorý historicky slúžil na viacero operácií. Moderný Git poskytuje samostatný príkaz `git switch`, určený špecificky na prácu s branchami.

Preto budeme v tomto projekte **preferovať `git switch`**.

**Viac informácií:** Git documentation – `git switch`.

</details>

---

<details>
<summary>

# 3. Commity

</summary>

## Čo je commit?

Commit predstavuje **uložený bod v histórii projektu**.

Obsahuje konkrétnu sadu zmien spolu s informáciou o tom, kto zmenu vytvoril, kedy vznikla a aký mala účel.

História projektu môže napríklad vyzerať:

```text
Add initial project structure
        │
        ▼
Add user registration
        │
        ▼
Add login validation
        │
        ▼
Fix invalid password handling
```

Každý krok predstavuje samostatný commit.

Commit preto nie je iba „uloženie projektu“. Mal by reprezentovať **jednu logickú zmenu**.

---

## Pred vytvorením commitu

Pred commitom najskôr skontrolujeme stav projektu:

```bash
git status
```

Následne je vhodné pozrieť si konkrétne zmeny:

```bash
git diff
```

Tým si overíme, **čo presne sa chystáme commitnúť**.

Potom vyberieme súbory, ktoré majú byť súčasťou commitu:

```bash
git add file.py
```

prípadne viacero súborov:

```bash
git add file1.py file2.py
```

Použiť môžeme aj:

```bash
git add .
```

Tento príkaz pridá všetky aktuálne zmeny v danom adresári.

Pred jeho použitím si však vždy skontroluj:

```bash
git status
```

aby si omylom nepridal súbory, ktoré nemajú byť súčasťou commitu.

---

## Veľkosť commitu

Commit by mal obsahovať **jednu logickú zmenu**.

Napríklad:

```text
Add user login form
```

je vhodný samostatný commit.

Nasledujúce zmeny spolu však nemusia súvisieť:

```text
Add user login
Fix image loading
Rewrite database layer
Update README
```

Ak ide o nezávislé zmeny, je lepšie ich rozdeliť do viacerých commitov.

Menšie a logicky oddelené commity majú viacero výhod:

* ľahšie sa kontrolujú,
* jednoduchšie sa hľadá, kedy vznikla chyba,
* ľahšie sa vracajú konkrétne zmeny,
* história projektu je zrozumiteľnejšia.

Nie je však potrebné robiť commit po každom upravenom riadku.

Cieľom je rozdeliť prácu na **rozumné logické celky**.

---

## Commit message

Commit musí mať stručný a zrozumiteľný názov.

Namiesto:

```text
update
changes
fix
test
final
final2
something
```

používame názvy, z ktorých je jasné, čo sa zmenilo:

```text
Add user authentication
Fix empty password validation
Update installation instructions
Refactor image loading service
```

V projekte odporúčame jednoduchý štýl založený na **Conventional Commits**:

```text
<typ>: <stručný popis zmeny>
```

Napríklad:

```text
feat: add user authentication

fix: handle empty password

docs: update installation guide

refactor: simplify image loader

test: add login validation tests
```

Najčastejšie typy:

| Typ        | Použitie                            |
| ---------- | ----------------------------------- |
| `feat`     | nová funkcionalita                  |
| `fix`      | oprava chyby                        |
| `docs`     | zmena dokumentácie                  |
| `refactor` | úprava kódu bez zmeny funkcionality |
| `test`     | pridanie alebo úprava testov        |
| `chore`    | technická alebo pomocná zmena       |

Nie je potrebné používať všetky možnosti Conventional Commits. Dôležité je predovšetkým to, aby bola história projektu **konzistentná a zrozumiteľná**.

**Viac informácií:** Conventional Commits specification.

---

## Vytvorenie commitu

Po pripravení súborov vytvoríme commit:

```bash
git commit -m "feat: add user authentication"
```

Následne môžeme skontrolovať históriu:

```bash
git log
```

Pre stručnejšiu podobu:

```bash
git log --oneline
```

</details>

---

<details>
<summary>

# 4. Push zmien

</summary>

Commity vytvorené pomocou:

```bash
git commit
```

existujú zatiaľ iba v **lokálnom repozitári**.

Aby sa branch a jej commity dostali na GitLab, musíme ich odoslať do vzdialeného repozitára.

Pri prvom pushi novej branche použijeme:

```bash
git push -u origin feature/user-login
```

Parameter `-u` nastaví prepojenie medzi lokálnou branchou a jej vzdialenou verziou.

Pri ďalších zmenách už následne stačí:

```bash
git push
```

</details>

---

<details>
<summary>

# 5. Merge Request

</summary>

Keď je práca v branche dokončená a otestovaná, vytvoríme na GitLabe **Merge Request**.

Merge Request slúži na:

* kontrolu vykonaných zmien,
* diskusiu o implementácii,
* pripomienkovanie kódu,
* vykonanie prípadných opráv,
* začlenenie dokončenej práce do `main`.

Workflow je teda:

```text
feature branch
      │
      ├── development
      ├── commits
      ├── testing
      └── push
             │
             ▼
       Merge Request
             │
             ├── review
             ├── corrections
             └── approval
                    │
                    ▼
                   main
```

---

## Pred vytvorením Merge Requestu

Skontroluj:

* či je funkcionalita dokončená,
* či projekt funguje,
* či si vykonal relevantné testy,
* či branch neobsahuje nepotrebné súbory,
* či neobsahuje heslá, tokeny alebo iné citlivé údaje,
* či majú commity zmysluplné názvy.

Merge Request by nemal slúžiť ako miesto, kam sa odkladá náhodne rozpracovaný kód.

---

## Popis Merge Requestu

Z názvu a popisu Merge Requestu by malo byť jasné:

* čo sa zmenilo,
* prečo bola zmena potrebná,
* prípadne ako bola zmena testovaná.

Napríklad:

```text
Add user authentication

Implemented login form and authentication against the backend API.
Added validation for invalid credentials and empty inputs.
```

Nie:

```text
changes
```

alebo:

```text
new version
```

</details>

---

<details>
<summary>

# 6. Opravy počas review

</summary>

Ak sa počas kontroly Merge Requestu nájde problém, **nevytvárame novú branch ani nový Merge Request**.

Pokračujeme v pôvodnej branche.

Napríklad:

```bash
git switch feature/user-login
```

Vykonáme požadované zmeny:

```bash
git add .
git commit -m "fix: handle invalid login response"
git push
```

Existujúci Merge Request sa automaticky aktualizuje o nové commity.

</details>

---

<details>
<summary>

# 7. Po merge

</summary>

Po začlenení Merge Requestu už feature branch spravidla nepotrebujeme.

Lokálne sa vrátime na `main`:

```bash
git switch main
```

A stiahneme aktuálny stav:

```bash
git pull
```

Následne môžeme začať novú úlohu vytvorením novej branche:

```bash
git switch -c feature/next-feature
```

Staré feature branches po úspešnom merge nie je potrebné dlhodobo udržiavať.

</details>

---

<details>
<summary>

# 8. `.gitignore`

</summary>

Nie všetky súbory, ktoré vzniknú počas vývoja, patria do Git repozitára.

Na definovanie súborov a adresárov, ktoré Git nemá sledovať, používame:

```text
.gitignore
```

Typickými príkladmi sú:

```text
.env
node_modules/
__pycache__/
.venv/
dist/
*.log
```

Konkrétny obsah `.gitignore` závisí od technológií použitých v projekte.

Súbor `.gitignore` je súčasťou repozitára, takže rovnaké pravidlá platia pre všetkých členov projektu.

> **Pozor:** Pridanie súboru do `.gitignore` neodstráni súbor, ktorý už Git sleduje. `.gitignore` sa používa predovšetkým na zabránenie pridaniu súborov, ktoré do repozitára nepatria.

**Viac informácií:** Git documentation – `.gitignore`.

</details>

---

<details>
<summary>

# 9. Citlivé údaje

</summary>

Do Git repozitára **nikdy necommitujeme citlivé údaje**, napríklad:

```text
passwords
API keys
access tokens
private keys
database credentials
```

Obzvlášť si dávaj pozor na súbory typu:

```text
.env
config.local.*
credentials.*
secrets.*
```

Takéto súbory by mali byť podľa potreby zahrnuté v `.gitignore`.

Ak aplikácia potrebuje environment variables, do repozitára môžeme pridať iba vzorový súbor, napríklad:

```text
.env.example
```

s hodnotami:

```text
DATABASE_URL=
API_KEY=
SECRET_KEY=
```

Skutočné hodnoty zostávajú iba v lokálnom `.env` súbore:

```text
.env
```

ktorý sa do repozitára neodosiela.

> Ak bol token, heslo alebo API kľúč už commitnutý a odoslaný do vzdialeného repozitára, nestačí ho jednoducho odstrániť v ďalšom commite. Citlivý údaj mohol zostať v Git histórii a mal by sa považovať za kompromitovaný.

</details>

---

<details>
<summary>

# 10. Kompletný príklad workflow

</summary>

Predstavme si, že začíname implementovať vyhľadávanie produktov.

Najskôr aktualizujeme `main`:

```bash
git switch main
git pull
```

Vytvoríme novú branch:

```bash
git switch -c feature/product-search
```

Pracujeme na funkcionalite.

Po určitej logickej zmene skontrolujeme stav:

```bash
git status
git diff
```

Pripravíme zmeny:

```bash
git add src/product_search.py
```

Vytvoríme commit:

```bash
git commit -m "feat: add product search"
```

Pokračujeme vo vývoji a napríklad pridáme validáciu:

```bash
git add src/product_search.py
git commit -m "feat: validate product search query"
```

Branch odošleme na GitLab:

```bash
git push -u origin feature/product-search
```

Na GitLabe vytvoríme:

```text
feature/product-search
        ↓
   Merge Request
        ↓
       main
```

Počas review vykonáme prípadné opravy v **rovnakej branche**:

```bash
git add .
git commit -m "fix: handle empty search query"
git push
```

Po schválení sa Merge Request mergne do `main`.

Následne:

```bash
git switch main
git pull
```

A pre ďalšiu úlohu vytvoríme **novú branch**.

</details>

---

<details open>
<summary>

# 11. Workflow v skratke

</summary>

Pri každej novej úlohe postupuj podľa nasledujúceho procesu:

```text
1. Aktualizuj main
        ↓
2. Vytvor novú branch
        ↓
3. Implementuj zmenu
        ↓
4. Skontroluj zmeny
        ↓
5. Vytvor logické commity
        ↓
6. Otestuj riešenie
        ↓
7. Pushni branch
        ↓
8. Vytvor Merge Request
        ↓
9. Zapracuj prípadné pripomienky
        ↓
10. Merge do main
        ↓
11. Aktualizuj lokálny main
```

</details>

Najdôležitejšie pravidlá sú:

> **Nepracuj priamo na `main`.**

> **Jedna branch by mala riešiť jednu konkrétnu úlohu.**

> **Commit by mal reprezentovať jednu logickú zmenu.**

> **Používaj zrozumiteľné názvy branchí a commitov.**

> **Pred commitom skontroluj `git status` a svoje zmeny.**

> **Pred Merge Requestom zmenu otestuj.**

> **Nikdy necommituj heslá, API kľúče, tokeny alebo iné citlivé údaje.**
