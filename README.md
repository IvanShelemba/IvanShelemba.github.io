# Сайт-портфоліо

Готові сторінки, збирати нічого не треба. Щоб подивитися, відкрий `index.html` у браузері. Англійська в корені, українська в `uk/`.

- `index.html`, `experience/`, `notes/`: про мене, досвід, нотатки
- `crownweave/`, `siteshade/`: сторінки проєктів
- `crownweave/privacy/`, `crownweave/terms/`, `siteshade/privacy/`, `siteshade/terms/`, `legal/`: юридичні документи
- `assets/`: стилі, скрипти, шрифти, картинки
- `source/`: тексти й шаблони, з яких зібрано сторінки

## Публікація

1. Створи на GitHub порожній публічний репозиторій `IvanShelemba.github.io`, без README.
2. У його налаштуваннях відкрий Settings → Pages і в полі Source вибери **GitHub Actions**.
3. У цій теці виконай:

```
git remote add origin https://github.com/IvanShelemba/IvanShelemba.github.io.git
git push -u origin main
```

Далі кожен push у `main` сам збирає сторінки й викладає їх (`.github/workflows/pages.yml`). Адреса: `https://ivanshelemba.github.io`. Для іншого домену зміни `BASE` у `source/build.py`.

## Як змінювати

- **Тексти** лежать у `source/text.py` (українська й англійська поруч) та у файлах `source/*.md`. Готові `.html` руками не редагуй, збірка їх перезапише.
- **Фото:** поклади квадратне фото в `source/` з назвою `photo.jpg` (або `.png`, `.webp`). Воно стане на місце ініціалів.
- **Подивитися в себе до push:** `python source/build.py`, потрібен Python із Pillow.
- Якщо міняєш `shade.js`, збери його через esbuild у `shade.bundle.js`.

## Чуже в проєкті

Шрифти Source Sans 3, PT Serif та Literata мають ліцензію SIL Open Font License 1.1, текст у `assets/fonts/OFL.md`.
