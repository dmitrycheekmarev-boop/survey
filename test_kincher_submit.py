import os, json
os.environ['SECRET_KEY'] = 'dev-secret-key-for-local-development-only-change-in-production-32chars!!'
os.environ['SEED_DEFAULTS'] = 'true'
os.environ['SESSION_HTTPS_ONLY'] = 'false'

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
response = client.post('/api/auth/login', json={'login': 'student', 'password': 'student123'})
cookies = response.cookies

response = client.post('/api/attempts', json={'version_id': 18}, cookies=cookies)
attempt_data = response.json()
attempt_id = attempt_data['attempt']['id']
print(f'Attempt ID: {attempt_id}')

# Build answers for all 15 questions
answers = []

# Q1 (331): single_yesno_justification
answers.append({'question_id': 331, 'option_ids': [], 'text': 'Нет, нельзя сделать такой вывод. Нужно проверить в светлом сухом подвале.', 'kincher_yesno': 'no'})

# Q2 (332): multi_yesno_single_justification
answers.append({'question_id': 332, 'option_ids': [], 'kincher_yesno': 'yes', 'kincher_sub': 'a'})
answers.append({'question_id': 332, 'option_ids': [], 'kincher_yesno': 'no', 'kincher_sub': 'b'})
answers.append({'question_id': 332, 'option_ids': [], 'text': 'а) Да, некоторые писатели - переводчики, значит они владеют языком. б) Нет, не все писатели - переводчики.', 'kincher_justification': True})

# Q3 (333)
answers.append({'question_id': 333, 'option_ids': [], 'text': 'Нет, вывод неверен.', 'kincher_yesno': 'no'})
answers.append({'question_id': 333, 'option_ids': [], 'text': 'Вывод неверен, так как некоторые деревья могут быть не садовыми.', 'kincher_justification': True})

# Q4 (334)
answers.append({'question_id': 334, 'option_ids': [], 'text': 'Нет, не единственный.', 'kincher_yesno': 'no'})
answers.append({'question_id': 334, 'option_ids': [], 'text': 'Вывод не единственный, так как некоторые обитатели леса могут быть зайцами, а могут и не быть.', 'kincher_justification': True})

# Q5 (335): multi_text_justification
answers.append({'question_id': 335, 'option_ids': [], 'text': 'Вова самый светлый', 'kincher_sub': 'a'})
answers.append({'question_id': 335, 'option_ids': [], 'text': 'Коля самый старший', 'kincher_sub': 'b'})
answers.append({'question_id': 335, 'option_ids': [], 'text': 'Сергей выше всех', 'kincher_sub': 'c'})
answers.append({'question_id': 335, 'option_ids': [], 'text': 'а) Вова светлее Сергея, значит Вова самый светлый. б) Коля старше Вовы, Вова старше Сергея -> Коля старше всех. в) Сергей выше Коли, Коля выше Вовы -> Сергей выше всех.', 'kincher_justification': True})

# Q6 (336)
answers.append({'question_id': 336, 'option_ids': [], 'text': 'Волков заняло место, отличное от Борисова и Григорьева, значит, Борисов и Григорьев заняли одинаковое место — второе, а Волков — первое.'})
answers.append({'question_id': 336, 'option_ids': [], 'text': 'Волков первое, Борисов и Григорьев второе.', 'kincher_justification': True})

# Q7 (337): multi_yesno_justification
answers.append({'question_id': 337, 'option_ids': [], 'kincher_yesno': 'yes', 'kincher_sub': 'a'})
answers.append({'question_id': 337, 'option_ids': [], 'text': 'При условии отсутствия движения.', 'kincher_sub': 'a', 'kincher_justification': True})
answers.append({'question_id': 337, 'option_ids': [], 'kincher_yesno': 'yes', 'kincher_sub': 'b'})
answers.append({'question_id': 337, 'option_ids': [], 'text': 'При условии отсутствия усиленного питания.', 'kincher_sub': 'b', 'kincher_justification': True})
answers.append({'question_id': 337, 'option_ids': [], 'kincher_yesno': 'yes', 'kincher_sub': 'c'})
answers.append({'question_id': 337, 'option_ids': [], 'text': 'При условии, что по отдельности ни одно не помогало.', 'kincher_sub': 'c', 'kincher_justification': True})

# Q8 (338)
answers.append({'question_id': 338, 'option_ids': [], 'text': 'Много разговаривали с соседями — это общая причина у всех троих.'})
answers.append({'question_id': 338, 'option_ids': [], 'text': 'Общая причина — разговор с соседями.', 'kincher_justification': True})

# Q9 (339)
answers.append({'question_id': 339, 'option_ids': [], 'text': 'Предложение "Воет вьюга" не относится к основной теме.'})
answers.append({'question_id': 339, 'option_ids': [], 'text': '"Воет вьюга" — не относится к теме про медведя.', 'kincher_justification': True})

# Q10 (340)
answers.append({'question_id': 340, 'option_ids': [], 'text': 'Предложение "Чайки тоже съедают рыбу на берегу" не относится к теме про пеликанов.'})
answers.append({'question_id': 340, 'option_ids': [], 'text': '"Чайки тоже съедают рыбу на берегу" — не относится к теме про пеликанов.', 'kincher_justification': True})

# Q11 (341)
answers.append({'question_id': 341, 'option_ids': [], 'text': 'Да, последнее предложение "А кругом стоит тишина" противоположно предпоследнему.', 'kincher_yesno': 'yes'})
answers.append({'question_id': 341, 'option_ids': [], 'text': 'Последнее предложение противоположно предпоследнему.', 'kincher_justification': True})

# Q12 (342)
answers.append({'question_id': 342, 'option_ids': [], 'text': 'Предложение "Дул тихий ветерок" не относится к теме про гнездышко.'})
answers.append({'question_id': 342, 'option_ids': [], 'text': 'Предложение про ветерок не относится к теме.', 'kincher_justification': True})

# Q13 (343)
answers.append({'question_id': 343, 'option_ids': [], 'text': 'Нужно пояснить неизвестные выражения или попросить сделать это того, кто выдвинул тезис.'})
answers.append({'question_id': 343, 'option_ids': [], 'text': 'Нужно прояснить термины.', 'kincher_justification': True})

# Q14 (344)
answers.append({'question_id': 344, 'option_ids': [], 'text': 'Неясно, что считать "несовместимым с человеческим достоинством" и как понимать термины "жестокий", "бесчеловечный".'})
answers.append({'question_id': 344, 'option_ids': [], 'text': 'Термины не определены.', 'kincher_justification': True})

# Q15 (345)
answers.append({'question_id': 345, 'option_ids': [], 'text': 'Водителя зовут так же, как и тебя, поскольку задача начинается со слов "Предположим, ты являешься водителем автобуса".'})
answers.append({'question_id': 345, 'option_ids': [], 'text': 'Водителя зовут так же, как и тебя.', 'kincher_justification': True})

print(f'Total answers: {len(answers)}')

response = client.post(f'/api/attempts/{attempt_id}/answers', json={'answers': answers, 'finish': True}, cookies=cookies)
print(f'Submit status: {response.status_code}')
print(f'Response: {response.json()}')