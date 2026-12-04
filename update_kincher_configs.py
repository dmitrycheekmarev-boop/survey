import psycopg2
import json

conn = psycopg2.connect('postgresql://postgres:pass@127.0.0.1:5432/tests')
conn.autocommit = True
cur = conn.cursor()

# Kincher configurations for each question
configs = {
    'CT_q01': {
        "type": "single_yesno_justification",
        "prompt": "Можно ли на основании этого сделать вывод, что белые листья появились из-за того, что растение стояло в темноте?",
        "yes_no_label": "Да / Нет",
        "justification_prompt": "Что нужно сделать, чтобы этот вывод стал обоснованным?"
    },
    'CT_q02': {
        "type": "multi_yesno_single_justification",
        "subquestions": [
            {"id": "a", "text": "Некоторые писатели отлично владеют иностранным языком.", "type": "yesno"},
            {"id": "b", "text": "Все писатели отлично владеют иностранным языком.", "type": "yesno"}
        ],
        "justification_prompt": "Обоснуй свой выбор."
    },
    'CT_q03': {
        "type": "single_yesno_justification",
        "prompt": "Правильно ли сделан этот вывод?",
        "yes_no_label": "Да / Нет",
        "justification_prompt": "Обоснуй."
    },
    'CT_q04': {
        "type": "single_yesno_justification",
        "prompt": "Это единственно возможный вывод?",
        "yes_no_label": "Да / Нет",
        "justification_prompt": "Обоснуй."
    },
    'CT_q05': {
        "type": "multi_text_justification",
        "subquestions": [
            {"id": "a", "text": "Коля темнее Сергея, а Вова светлее Сергея. Кто самый светлый?", "type": "text"},
            {"id": "b", "text": "Сергей младше Вовы, а Коля старше Вовы. Кто самый старший?", "type": "text"},
            {"id": "c", "text": "Вова ниже Коли, а Сергей выше Коли. Кто выше всех?", "type": "text"}
        ],
        "justification_prompt": "Обоснуй каждый ответ."
    },
    'CT_q06': {
        "type": "single_text_justification",
        "prompt": "Какое место занял каждый, если Борисов и Волков, Григорьев и Волков заняли разные места?",
        "justification_prompt": "Обоснуй."
    },
    'CT_q07': {
        "type": "multi_yesno_justification",
        "subquestions": [
            {"id": "a", "text": "От усиленного питания", "type": "yesno", "justification_prompt": "при каком условии?"},
            {"id": "b", "text": "От движения", "type": "yesno", "justification_prompt": "при каком условии?"},
            {"id": "c", "text": "От усиленного питания и движения вместе", "type": "yesno", "justification_prompt": "при каком условии?"}
        ]
    },
    'CT_q08': {
        "type": "single_text_justification",
        "prompt": "Какова общая причина ошибок у всех троих?",
        "justification_prompt": "Обоснуй."
    },
    'CT_q09': {
        "type": "single_text_justification",
        "prompt": "Есть ли в нём предложение, не связанное с основной темой?",
        "justification_prompt": "Обоснуй."
    },
    'CT_q10': {
        "type": "single_text_justification",
        "prompt": "Найди предложение, не соответствующее его основной теме.",
        "justification_prompt": "Обоснуй."
    },
    'CT_q11': {
        "type": "single_yesno_justification",
        "prompt": "Подумай, нет ли в этом тексте предложения, противоположного по значению другим?",
        "yes_no_label": "Да / Нет",
        "justification_prompt": "Если есть, то какого?"
    },
    'CT_q12': {
        "type": "single_text_justification",
        "prompt": "Найди предложение, которое не относится к основной теме текста.",
        "justification_prompt": "Обоснуй."
    },
    'CT_q13': {
        "type": "single_text_justification",
        "prompt": "Что нужно сделать, если в рассуждении противника применена такая уловка — использование неопределённых понятий?",
        "justification_prompt": "Обоснуй."
    },
    'CT_q14': {
        "type": "single_text_justification",
        "prompt": "Что неясно в этом утверждении?",
        "justification_prompt": "Обоснуй."
    },
    'CT_q15': {
        "type": "single_text_justification",
        "prompt": "Как зовут водителя автобуса?",
        "justification_prompt": "Обоснуй."
    },
}

import psycopg2

conn = psycopg2.connect('postgresql://postgres:pass@127.0.0.1:5432/tests')
conn.autocommit = True
cur = conn.cursor()

# Update each question with its config
for code, config in configs.items():
    cur.execute("""
        UPDATE questions SET kincher_config = %s
        WHERE code = %s AND version_id = 18
    """, (json.dumps(config, ensure_ascii=False), code))
    print(f'Updated {code}: {cur.rowcount} rows')

cur.close()
conn.close()
print('Done!')