import re

with open('models.py', 'rb') as f:
    content = f.read()

# Fix the Question class attributes indentation
old = b'''    id = Column(BIGINT, primary_key=True, autoincrement=True)
        version_id = Column(BIGINT, fk("test_versions.id", "CASCADE"), nullable=False)
        order_num = Column(Integer, nullable=False)
        code = Column(String(50), nullable=False)
        text = Column(Text, nullable=False)
        question_type = Column(String(30), nullable=False, default=QuestionType.SINGLE_CHOICE.value)
        is_required = Column(Boolean, nullable=False, default=True)
        kincher_config = Column(JSONB, nullable=True)  # Конфигурация для Кинчера

        # --- связи ---
    version: TestVersion = relationship("TestVersion", back_populates="questions")'''

new = b'''    id = Column(BIGINT, primary_key=True, autoincrement=True)
    version_id = Column(BIGINT, fk("test_versions.id", "CASCADE"), nullable=False)
    order_num = Column(Integer, nullable=False)
    code = Column(String(50), nullable=False)
    text = Column(Text, nullable=False)
    question_type = Column(String(30), nullable=False, default=QuestionType.SINGLE_CHOICE.value)
    is_required = Column(Boolean, nullable=False, default=True)
    kincher_config = Column(JSONB, nullable=True)  # Конфигурация для Кинчера

    # --- связи ---
    version: TestVersion = relationship("TestVersion", back_populates="questions")'''

content = content.replace(old, new)

with open('models.py', 'wb') as f:
    f.write(content)

print('Fixed')