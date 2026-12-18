# Стихи и заметки

Минималистичный сайт со стихами и заметками.

- `index.html` — сам сайт (его показывает GitHub Pages).
- `src/items.json` — все тексты: стихи (`kind: poems`) и заметки (`kind: notes`), по порядку от старых к новым.
- `src/tpl.html` — оформление.
- `src/build.py` — собирает `index.html` из текстов и оформления:

```
python3 src/build.py src/items.json src/tpl.html index.html
```

Чтобы добавить стих, допиши его в конец `src/items.json` и пересобери страницу.
