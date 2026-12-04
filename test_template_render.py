import os
os.environ['SECRET_KEY'] = 'dev-secret-key-for-local-development-only-change-in-production-32chars!!'
os.environ['SEED_DEFAULTS'] = 'true'
os.environ['SESSION_HTTPS_ONLY'] = 'false'

from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory='templates')

class MockQuestion:
    def __init__(self):
        self.id = 332
        self.order_num = 2
        self.code = 'CT_q02'
        self.text = 'Test question'
        self.question_type = 'kincher'
        self.is_required = True
        self.kincher_config = {
            'type': 'multi_yesno_single_justification',
            'justification_prompt': 'Обоснуй свой выбор.',
            'subquestions': [
                {'id': 'a', 'text': 'Test a', 'type': 'yesno'},
                {'id': 'b', 'text': 'Test b', 'type': 'yesno'}
            ]
        }
        self.answer_options = []

class MockVersion:
    def __init__(self):
        self.id = 18
        self.test = type('obj', (object,), {'id': 17, 'title': 'Test', 'code': 'KINCHER'})()
        self.instruction = 'Test instruction'
        self.questions = [MockQuestion()]
        self.scales = []

class MockAttempt:
    def __init__(self):
        self.id = 1
        self.is_finished = False
        self.version = MockVersion()

class MockUser:
    def has_role(self, role):
        return True

try:
    templates = Jinja2Templates(directory='templates')
    template = templates.get_template('attempt.html')
    content = template.render(
        attempt=type('MockAttempt', (), {
            'id': 1,
            'is_finished': False,
            'version': type('MockVersion', (), {
                'id': 18,
                'test': type('obj', (object,), {'id': 17, 'title': 'Test', 'code': 'KINCHER'})(),
                'instruction': 'Test instruction',
                'questions': [MockQuestion()],
                'scales': []
            })()
        })(),
        user=type('MockUser', (), {'has_role': lambda self, role: True})()
    )
    
    if 'placeholder="Напишите ваше обоснование..."' in content:
        print('SUCCESS: Justification textarea found in rendered template')
    else:
        print('FAIL: Justification textarea NOT found in rendered template')
        
    if 'placeholder="Напишите ваше обоснование..."' in content:
        print('Text found in content')
    else:
        print('Text NOT in content')
        
    if 'multi_yesno_single_justification' in content:
        print('Type found in content')
    else:
        print('Type NOT in content')
        
except Exception as e:
    print(f'Error rendering template: {e}')
    import traceback
    traceback.print_exc()