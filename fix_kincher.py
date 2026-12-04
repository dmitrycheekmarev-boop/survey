import psycopg2

conn = psycopg2.connect('postgresql://postgres:pass@127.0.0.1:5432/tests')
conn.autocommit = False
cur = conn.cursor()

# Get scale IDs for version 18
cur.execute("SELECT id, code FROM scales WHERE version_id=18 ORDER BY order_num")
scales = cur.fetchall()
scale_map = {code: id for id, code in scales}
print('Scales:', scale_map)

# Get question IDs for version 18
cur.execute("SELECT id, order_num, code FROM questions WHERE version_id=18 ORDER BY order_num")
questions = cur.fetchall()
q_map = {code: (qid, order_num) for qid, order_num, code in questions}
print('Questions:', q_map)

# Keywords data from kincher_import.sql
# Format: question_code -> list of (raw_value, scale_code, score)
keywords_data = {
    'CT_q01': [
        ('две причины', 'CAUSES', 2),
        ('одна причина', 'CAUSES', 1),
        ('нет', 'CAUSES', 1),
    ],
    'CT_q02': [
        ('не все писатели переводчики', 'INFERENCE', 2),
        ('нельзя', 'INFERENCE', 1),
    ],
    'CT_q03': [
        ('деревья могут быть не садовыми', 'INFERENCE', 2),
    ],
    'CT_q04': [
        ('неопределённый вывод', 'INFERENCE', 2),
    ],
    'CT_q05': [
        ('Вова', 'SEQUENCE', 1),
        ('перебор', 'SEQUENCE', 1),
        ('Коля', 'SEQUENCE', 1),
        ('Сергей', 'SEQUENCE', 1),
    ],
    'CT_q06': [
        ('Волков первое, Борисов и Григорьев второе', 'SEQUENCE', 2),
    ],
    'CT_q07': [
        ('отсутствие движения', 'CAUSES', 1),
        ('отсутствие питания', 'CAUSES', 1),
        ('по отдельности не помогало', 'CAUSES', 1),
    ],
    'CT_q08': [
        ('разговаривали с соседями', 'CAUSES', 1),
    ],
    'CT_q09': [
        ('воет вьюга', 'TEXTS', 1),
    ],
    'CT_q10': [
        ('чайки', 'TEXTS', 1),
    ],
    'CT_q11': [
        ('тишина противоположна стуку', 'TEXTS', 1),
    ],
    'CT_q12': [
        ('ветерок не относится к теме', 'TEXTS', 1),
    ],
    'CT_q13': [
        ('объяснить термины', 'TERMS', 2),
    ],
    'CT_q14': [
        ('неясны определения', 'TERMS', 1),
    ],
    'CT_q15': [
        ('водитель - это ты', 'RELEVANCE', 1),
    ],
}

# Insert keywords and keyword_scores
for q_code, keywords in keywords_data.items():
    if q_code not in q_map:
        print(f'Warning: question {q_code} not found')
        continue
    qid, _ = q_map[q_code]
    
    for raw_value, scale_code, score in keywords:
        # Insert keyword
        cur.execute("""
            INSERT INTO question_keywords (question_id, raw_value)
            VALUES (%s, %s)
            RETURNING id
        """, (qid, raw_value))
        keyword_id = cur.fetchone()[0]
        
        # Insert keyword_score
        scale_id = scale_map[scale_code]
        cur.execute("""
            INSERT INTO keyword_scores (keyword_id, scale_id, score)
            VALUES (%s, %s, %s)
        """, (keyword_id, scale_id, score))

print('All keywords and scores inserted!')
conn.commit()
cur.close()
conn.close()
print('Done!')