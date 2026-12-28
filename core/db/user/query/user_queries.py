"""Запросы к таблице person. Значения передаются отдельно от SQL."""


GET_BY_ID = """
SELECT id, age, first_name, money, second_name, sex, house_id
FROM person
WHERE id = %s
"""
