import psycopg2

conn = psycopg2.connect('postgresql://postgres:pass@127.0.0.1:5432/tests')
conn.autocommit = False
cur = conn.cursor()

# 1. Update test (id=7)
cur.execute("""
    UPDATE tests SET code=%s, title=%s, description=%s, is_active=%s, updated_at=NOW() WHERE id=7
""", ('SPD11', 'СПД-11 МОДРН', 'Методика изучения социально-психологических свойств личности (11-16 лет). 75 вопросов, 5 шкал.', True))
print('Test updated')

# 2. Update version (id=8) instruction
instruction = """Инструкция. Тебе предлагается ряд вопросов, которые помогут определить некоторые свойства твоей личности. Здесь не может быть ответов 'правильных' и 'ошибочных'. Мы ждем твой ответ, основанный на твоем мнении. Отвечая на каждый вопрос, выбери ответ, который в наибольшей степени соответствует твоему мнению о себе.

Если ты согласен с утверждением – ДА, не согласен – НЕТ, если не уверен – ИНОГДА."""
cur.execute("UPDATE test_versions SET instruction=%s WHERE id=8", (instruction,))
print('Version updated')

# 3. Delete old scales for version 8
cur.execute("DELETE FROM scales WHERE version_id=8")
print('Old scales deleted')

# 4. Insert 5 correct scales
cur.execute("""
    INSERT INTO scales (version_id, code, name, order_num, scale_type, min_score, max_score, interpretation)
    VALUES
      (8, 'SOP', 'Социально обусловленное поведение (СОП)', 0, 'sum', 0, 30, 'Вопросы 1-15. Просоциальное поведение.'),
      (8, 'DP', 'Делинквентное (допротивоправное) поведение (ДП)', 1, 'sum', 0, 30, 'Вопросы 16-30.'),
      (8, 'ZP', 'Зависимое (аддиктивное) поведение (ЗП)', 2, 'sum', 0, 30, 'Вопросы 31-45.'),
      (8, 'AP', 'Агрессивное поведение (АП)', 3, 'sum', 0, 30, 'Вопросы 46-60. Вербальная и физическая агрессия.'),
      (8, 'SP', 'Самоповреждающее поведение (СП)', 4, 'sum', 0, 30, 'Вопросы 61-75. Аутоагрессивное поведение.')
    RETURNING id, code
""")
scales = cur.fetchall()
scale_map = {code: id for id, code in scales}
print('Scales inserted:', scale_map)

# 5. Delete old questions for version 8
cur.execute("DELETE FROM questions WHERE version_id=8")
print('Old questions deleted')

conn.commit()
cur.close()
conn.close()
print('Step 1-5 done')