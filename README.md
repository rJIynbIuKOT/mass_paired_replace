# mass_paired_replace

Скрипт `replace_names.py` заменяет английские имена на русские в первом столбце CSV.

## Что нужно рядом со скриптом

- `paire.txt` — пары замен в формате `EnglishName<TAB>РусскоеИмя`
- `data.csv` — входной CSV

## Запуск

```bash
python3 replace_names.py
```

После запуска создаётся файл `data_replaced.csv` с заменами.

Если нужно перезаписать исходный файл:

```bash
mv data_replaced.csv data.csv
```

