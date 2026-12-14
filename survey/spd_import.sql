-- SPD-11 МОДРН Import Script
-- Run this on PostgreSQL or SQLite

BEGIN;

-- 1. Create test
INSERT INTO tests (code, title, description, is_active, created_at, created_by)
VALUES ('SPD11', 'СПД-11 МОДРН', 'Методика изучения социально-психологических свойств личности (11-16 лет). 75 вопросов, 5 шкал.', true, NOW(), 1)
ON CONFLICT (code) DO UPDATE SET title = EXCLUDED.title, description = EXCLUDED.description, is_active = EXCLUDED.is_active
RETURNING id;

-- Get test_id (assume 2 if test 1 exists)
-- 2. Create version
INSERT INTO test_versions (test_id, version_no, instruction, is_published, created_by, created_at)
VALUES (2, 1, 'Инструкция. Тебе предлагается ряд вопросов, которые помогут определить некоторые свойства твоей личности. Здесь не может быть ответов «правильных» и «ошибочных». Мы ждем твой ответ, основанный на твоем мнении. Отвечая на каждый вопрос, выбери ответ, который в наибольшей степени соответствует твоему мнению о себе.

Если ты согласен с утверждением – ДА, не согласен – НЕТ, если не уверен – ИНОГДА.', true, 1, NOW())
RETURNING id;

-- Get version_id (assume 2)
-- 3. Create 5 scales
INSERT INTO scales (version_id, code, name, order_num, scale_type, min_score, max_score, description, created_at)
VALUES
  (2, 'SOP', 'Социально обусловленное поведение (СОП)', 0, 'sum', 0, 30, 'Вопросы 1-15. Просоциальное поведение.', NOW()),
  (2, 'DP', 'Делинквентное (допротивоправное) поведение (ДП)', 1, 'sum', 0, 30, 'Вопросы 16-30.', NOW()),
  (2, 'ZP', 'Зависимое (аддиктивное) поведение (ЗП)', 2, 'sum', 0, 30, 'Вопросы 31-45.', NOW()),
  (2, 'AP', 'Агрессивное поведение (АП)', 3, 'sum', 0, 30, 'Вопросы 46-60. Вербальная и физическая агрессия.', NOW()),
  (2, 'SP', 'Самоповреждающее поведение (СП)', 4, 'sum', 0, 30, 'Вопросы 61-75. Аутоагрессивное поведение.', NOW());

-- Get scale IDs (assume 3,4,5,6,7 for version 2)
-- 4. Create 75 questions with options
-- Questions 1-15 -> SOP (scale_id=3)
-- Questions 16-30 -> DP (scale_id=4)
-- Questions 31-45 -> ZP (scale_id=5)
-- Questions 46-60 -> AP (scale_id=6)
-- Questions 61-75 -> SP (scale_id=7)

-- Helper: insert question with 3 options (Да=2, Иногда=1, Нет=0)
-- We'll use a DO block for PostgreSQL or just sequential inserts for SQLite

-- SOP questions (1-15)
INSERT INTO questions (version_id, order_num, code, text, question_type, is_required, created_at) VALUES
  (2, 1, 'SPD01', 'Я всегда сдерживаю свои обещания.', 'single_choice', true, NOW()),
  (2, 2, 'SPD02', 'У меня бывают мысли, которыми я не хотел бы делиться.', 'single_choice', true, NOW()),
  (2, 3, 'SPD03', 'Разозлившись, я нередко выхожу из себя.', 'single_choice', true, NOW()),
  (2, 4, 'SPD04', 'Бывает, что я сплетничаю.', 'single_choice', true, NOW()),
  (2, 5, 'SPD05', 'Бывает, что я говорю о вещах, в которых ничего не смыслю.', 'single_choice', true, NOW()),
  (2, 6, 'SPD06', 'Я всегда говорю только правду.', 'single_choice', true, NOW()),
  (2, 7, 'SPD07', 'Я люблю прихвастнуть.', 'single_choice', true, NOW()),
  (2, 8, 'SPD08', 'Я никогда не опаздываю.', 'single_choice', true, NOW()),
  (2, 9, 'SPD09', 'Все свои привычки я считаю хорошими.', 'single_choice', true, NOW()),
  (2, 10, 'SPD10', 'Бывает, спорю и ссорюсь с родителями.', 'single_choice', true, NOW()),
  (2, 11, 'SPD11', 'Бывает, я перехожу улицу там, где мне удобно, а не там, где положено.', 'single_choice', true, NOW()),
  (2, 12, 'SPD12', 'Я всегда покупаю билет в транспорте.', 'single_choice', true, NOW()),
  (2, 13, 'SPD13', 'Бывает, мне хочется выругаться грубыми нецензурными словами.', 'single_choice', true, NOW()),
  (2, 14, 'SPD14', 'Среди моих знакомых есть люди, которые мне не нравятся.', 'single_choice', true, NOW()),
  (2, 15, 'SPD15', 'Я никогда не нарушаю правил общественного поведения.', 'single_choice', true, NOW());

-- DP questions (16-30)
INSERT INTO questions (version_id, order_num, code, text, question_type, is_required, created_at) VALUES
  (2, 16, 'SPD16', 'Я не хочу учиться и работать.', 'single_choice', true, NOW()),
  (2, 17, 'SPD17', 'Я могу уйти из дома жить в другое место.', 'single_choice', true, NOW()),
  (2, 18, 'SPD18', 'Меня забирали в полицию за плохое поведение.', 'single_choice', true, NOW()),
  (2, 19, 'SPD19', 'Я могу взять чужое, если мне надо или очень хочется.', 'single_choice', true, NOW()),
  (2, 20, 'SPD20', 'Состою на учете в подразделении по делам несовершеннолетних.', 'single_choice', true, NOW()),
  (2, 21, 'SPD21', 'Меня часто обижают окружающие (обзывают, бьют, отбирают деньги и вещи).', 'single_choice', true, NOW()),
  (2, 22, 'SPD22', 'У меня есть судимые родственники и/или знакомые.', 'single_choice', true, NOW()),
  (2, 23, 'SPD23', 'У меня бывают сильные желания, которые обязательно надо исполнить.', 'single_choice', true, NOW()),
  (2, 24, 'SPD24', 'У меня бывает желание отомстить, восстановить справедливость.', 'single_choice', true, NOW()),
  (2, 25, 'SPD25', 'Я не верю окружающим.', 'single_choice', true, NOW()),
  (2, 26, 'SPD26', 'Хочу быть великим и всесильным.', 'single_choice', true, NOW()),
  (2, 27, 'SPD27', 'Я испытываю отчаяние, обиду, бессильный гнев.', 'single_choice', true, NOW()),
  (2, 28, 'SPD28', 'Я завидую своим одноклассникам, другим людям, взрослым.', 'single_choice', true, NOW()),
  (2, 29, 'SPD29', 'Если нельзя, но очень хочется – значит можно.', 'single_choice', true, NOW()),
  (2, 30, 'SPD30', 'Сильным и богатым людям необязательно соблюдать все правила и законы.', 'single_choice', true, NOW());

-- ZP questions (31-45)
INSERT INTO questions (version_id, order_num, code, text, question_type, is_required, created_at) VALUES
  (2, 31, 'SPD31', 'Я курю.', 'single_choice', true, NOW()),
  (2, 32, 'SPD32', 'Я употребляю пиво и/или другие спиртные напитки.', 'single_choice', true, NOW()),
  (2, 33, 'SPD33', 'Я нюхал клей, растворители, пробовал наркотики, курительные смеси.', 'single_choice', true, NOW()),
  (2, 34, 'SPD34', 'Мои родители злоупотребляют спиртным.', 'single_choice', true, NOW()),
  (2, 35, 'SPD35', 'Мои друзья курят, употребляют спиртное.', 'single_choice', true, NOW()),
  (2, 36, 'SPD36', 'Люди пьют за компанию, для поддержания хорошего настроения.', 'single_choice', true, NOW()),
  (2, 37, 'SPD37', 'Пить и курить – это признаки взрослости.', 'single_choice', true, NOW()),
  (2, 38, 'SPD38', 'Я пью/курю из-за проблем в семье, школе, от одиночества.', 'single_choice', true, NOW()),
  (2, 39, 'SPD39', 'Дети и взрослые пьют и курят, потому что это модно и доступно.', 'single_choice', true, NOW()),
  (2, 40, 'SPD40', 'Дети пьют и курят из любопытства, по глупости.', 'single_choice', true, NOW()),
  (2, 41, 'SPD41', 'Удовольствие — это главное, к чему стоит стремиться в жизни.', 'single_choice', true, NOW()),
  (2, 42, 'SPD42', 'Мне необходимы сильные переживания и чувства.', 'single_choice', true, NOW()),
  (2, 43, 'SPD43', 'Я хотел бы попробовать спиртное, сигареты, наркотики, если бы этого никто не узнал.', 'single_choice', true, NOW()),
  (2, 44, 'SPD44', 'Вредное воздействие на человека алкоголя и табака сильно преувеличивают.', 'single_choice', true, NOW()),
  (2, 45, 'SPD45', 'Если в моей компании будет принято, то и я буду курить и пить пиво.', 'single_choice', true, NOW());

-- AP questions (46-60)
INSERT INTO questions (version_id, order_num, code, text, question_type, is_required, created_at) VALUES
  (2, 46, 'SPD46', 'Я редко жалею животных, людей.', 'single_choice', true, NOW()),
  (2, 47, 'SPD47', 'Я часто пререкаюсь или ругаюсь с учителями, одноклассниками.', 'single_choice', true, NOW()),
  (2, 48, 'SPD48', 'Я часто ссорюсь с родителями.', 'single_choice', true, NOW()),
  (2, 49, 'SPD49', 'Я не прощаю обиды.', 'single_choice', true, NOW()),
  (2, 50, 'SPD50', 'Если у меня плохое настроение, то я испорчу его еще кому-нибудь.', 'single_choice', true, NOW()),
  (2, 51, 'SPD51', 'Люблю посплетничать.', 'single_choice', true, NOW()),
  (2, 52, 'SPD52', 'Люблю, чтобы мне подчинялись.', 'single_choice', true, NOW()),
  (2, 53, 'SPD53', 'Предпочитаю споры решать дракой, а не словами.', 'single_choice', true, NOW()),
  (2, 54, 'SPD54', 'За компанию с друзьями могу что-нибудь сломать, приставать к посторонним.', 'single_choice', true, NOW()),
  (2, 55, 'SPD55', 'Часто испытываю раздражение, отвращение, злость, ярость, бешенство.', 'single_choice', true, NOW()),
  (2, 56, 'SPD56', 'У меня бывает желание что-то сломать, громко хлопнуть дверью, покричать, поругаться или подраться.', 'single_choice', true, NOW()),
  (2, 57, 'SPD57', 'В порыве гнева я могу накричать или ударить кого-то.', 'single_choice', true, NOW()),
  (2, 58, 'SPD58', 'Я охотно бы участвовал в каких-нибудь боевых действиях.', 'single_choice', true, NOW()),
  (2, 59, 'SPD59', 'Могу нарочно испортить чужую вещь, если мне что-то не нравится.', 'single_choice', true, NOW()),
  (2, 60, 'SPD60', 'Я хочу быть взрослым и сильным.', 'single_choice', true, NOW());

-- SP questions (61-75)
INSERT INTO questions (version_id, order_num, code, text, question_type, is_required, created_at) VALUES
  (2, 61, 'SPD61', 'Я чувствую, что меня никто не понимает, мной никто не интересуется.', 'single_choice', true, NOW()),
  (2, 62, 'SPD62', 'Я чувствую, что от меня ничего не зависит, безнадежность, беспомощность.', 'single_choice', true, NOW()),
  (2, 63, 'SPD63', 'Я могу причинить себе боль.', 'single_choice', true, NOW()),
  (2, 64, 'SPD64', 'Я бы взялся за опасное для жизни дело, если бы за это хорошо заплатили.', 'single_choice', true, NOW()),
  (2, 65, 'SPD65', 'Было бы лучше, если бы я умер.', 'single_choice', true, NOW()),
  (2, 66, 'SPD66', 'Я испытываю чувство вины перед окружающими, родителями.', 'single_choice', true, NOW()),
  (2, 67, 'SPD67', 'Я не люблю решать проблемы сам.', 'single_choice', true, NOW()),
  (2, 68, 'SPD68', 'У меня есть желания, которые никак не могут исполниться.', 'single_choice', true, NOW()),
  (2, 69, 'SPD69', 'Я не очень хороший человек.', 'single_choice', true, NOW()),
  (2, 70, 'SPD70', 'Я не всегда понимаю, что можно делать, а что нельзя.', 'single_choice', true, NOW()),
  (2, 71, 'SPD71', 'Я часто не могу решиться на какой-либо поступок.', 'single_choice', true, NOW()),
  (2, 72, 'SPD72', 'Когда я стою на мосту, то меня иногда так и тянет прыгнуть вниз.', 'single_choice', true, NOW()),
  (2, 73, 'SPD73', 'Я нуждаюсь в теплых, доверительных отношениях.', 'single_choice', true, NOW()),
  (2, 74, 'SPD74', 'Терпеть боль назло мне бывает даже приятно.', 'single_choice', true, NOW()),
  (2, 75, 'SPD75', 'Я испытываю потребность в острых ощущениях.', 'single_choice', true, NOW());

-- Now insert options for all 75 questions
-- Each question gets 3 options: Да (2), Иногда (1), Нет (0)
-- We need to link options to their scale scores

-- First, get question IDs for version 2 (they should be sequential from last insert)
-- Then insert options with scores pointing to correct scale

-- SOP questions (1-15) -> scale_id=3
-- DP questions (16-30) -> scale_id=4
-- ZP questions (31-45) -> scale_id=5
-- AP questions (46-60) -> scale_id=6
-- SP questions (61-75) -> scale_id=7

-- We'll use a more practical approach: insert options with raw_value as the answer text
-- and scores via option_scores table

-- For SQLite compatibility, we'll do this in application logic instead
-- This SQL creates the structure; options/scores need to be added via the editor or a script

COMMIT;

-- Note: After running this, use the web editor (/tests/2/edit?version_id=2) to add options to each question:
-- For each question, add 3 options:
--   1. text="Да", raw_value="yes", scores: {<scale_id>: 2}
--   2. text="Иногда", raw_value="sometimes", scores: {<scale_id>: 1}
--   3. text="Нет", raw_value="no", scores: {<scale_id>: 0}
-- Where <scale_id> is 3 for q1-15, 4 for q16-30, 5 for q31-45, 6 for q46-60, 7 for q61-75