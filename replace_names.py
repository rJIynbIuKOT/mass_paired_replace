#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для замены английских имён на русские в CSV файле.
Использует пары замен из файла paire.txt
"""

import csv
import sys
from pathlib import Path


def load_replacements(paire_file):
    """
    Загружает пары замен из файла.
    Возвращает словарь {английское_имя: русское_имя}
    """
    replacements = {}
    
    with open(paire_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            # Разделяем по табуляции
            parts = line.split('\t')
            if len(parts) == 2:
                english_name = parts[0].strip()
                russian_name = parts[1].strip()
                if english_name and russian_name:
                    replacements[english_name] = russian_name
    
    return replacements


def replace_names_in_text(text, replacements):
    """
    Заменяет все английские имена на русские в тексте.
    """
    result = text
    
    # Сортируем имена по длине (от длинных к коротким)
    # чтобы избежать случайных замен части имени
    sorted_names = sorted(replacements.keys(), key=len, reverse=True)
    
    for english_name in sorted_names:
        russian_name = replacements[english_name]
        result = result.replace(english_name, russian_name)
    
    return result


def process_csv(input_file, output_file, replacements):
    """
    Обрабатывает CSV файл, заменяя имена в первом столбце.
    """
    rows_processed = 0
    replacements_count = 0
    
    with open(input_file, 'r', encoding='utf-8', newline='') as infile:
        with open(output_file, 'w', encoding='utf-8', newline='') as outfile:
            reader = csv.reader(infile)
            writer = csv.writer(outfile)
            
            for row in reader:
                if row:
                    # Обрабатываем первый столбец (translated)
                    if len(row) > 0:
                        original_text = row[0]
                        new_text = replace_names_in_text(original_text, replacements)
                        
                        if original_text != new_text:
                            replacements_count += 1
                        
                        row[0] = new_text
                    
                    writer.writerow(row)
                    rows_processed += 1
    
    return rows_processed, replacements_count


def main():
    # Пути к файлам
    script_dir = Path(__file__).parent
    paire_file = script_dir / 'paire.txt'
    input_csv = script_dir / 'data.csv'
    output_csv = script_dir / 'data_replaced.csv'
    
    # Проверяем существование файлов
    if not paire_file.exists():
        print(f"Ошибка: файл {paire_file} не найден!", file=sys.stderr)
        sys.exit(1)
    
    if not input_csv.exists():
        print(f"Ошибка: файл {input_csv} не найден!", file=sys.stderr)
        sys.exit(1)
    
    print("Загрузка пар замен из paire.txt...")
    replacements = load_replacements(paire_file)
    print(f"Загружено {len(replacements)} пар имён для замены")
    
    print(f"\nОбработка файла {input_csv.name}...")
    rows_processed, replacements_count = process_csv(input_csv, output_csv, replacements)
    
    print(f"\nГотово!")
    print(f"Обработано строк: {rows_processed}")
    print(f"Строк с заменами: {replacements_count}")
    print(f"Результат сохранён в: {output_csv}")
    print(f"\nЧтобы заменить оригинальный файл, выполните:")
    print(f"  mv {output_csv.name} {input_csv.name}")


if __name__ == '__main__':
    main()
