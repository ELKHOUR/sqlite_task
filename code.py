import sqlite3
import sys
from pathlib import Path


message = """
    'a' => Add New Task 
    'd' => Delete A Task 
    's' => Show All Task
    'u' => Update A Task 
    'q' => Quit the App
    Please choose an option:
"""

user_input = input(message).strip().lower()
commands_list = ['a', 'd', 's', 'u', 'q']
user_id = 2

try:
    conn = sqlite3.connect('tasks.db')
    crsr = conn.cursor()
except:
    print('Connection Error')
finally:
    if (conn):
        #Create Table
        sql_command = """ CREATE TABLE IF NOT EXISTS tasks (
        user_id INTEGER,
        task_name VARCHAR(20),
        description TEXT)"""
        crsr.execute(sql_command)


        def show_tasks():
            crsr.execute(f"SELECT * FROM tasks Where user_id='{user_id}'")

            results = crsr.fetchall()
            print(f"{len(results)} tasks found")
            if len(results) > 0:
                for task in results:
                    print(f"Task Name: {task[0]} AND", end=' ')
                    print(f"Description: {task[1]}")
            conn.commit()

        def add_task():
            task_name = input('Enter Task Name: ').strip()
            des = input('Enter Task Description: ').strip()

            crsr.execute(f'INSERT INTO tasks (user_id, task_name, description) VALUES ("{user_id}", "{task_name}", "{des}")')
            conn.commit()
            print('Task Added Successfully')

        def delete_task():
            del_task = input('Enter Task Name Which You Wont To Delete It : ').strip()
            crsr.execute(f"DELETE FROM tasks WHERE user_id='{user_id}' and task_name='{del_task}'")
            conn.commit()

        def update_task():
            task_name = input('Enter Task Name Which You Wont To Update It: ').strip()
            crsr.execute(f"SELECT * FROM tasks WHERE user_id='{user_id}' and task_name='{task_name}'")
            results = crsr.fetchall()

            if not results:
                print('Task Not Found')
            else:
                des = input('Enter Task Description: ').strip()
                crsr.execute(f'UPDATE tasks SET description="{des}" WHERE user_id="{user_id}" and task_name="{task_name}"')

                conn.commit()
                print('Task Updated successfully')

        def end_app():
            print('Program Closed Thank You')
            exit()


        if user_input in commands_list:
            if user_input == 's':
                show_tasks()

            elif user_input == 'a':
                add_task()

            elif user_input == 'd':
                delete_task()

            elif user_input == 'u':
                update_task()

            else:
                end_app()



    else:
        print('Sorry This Command Is Not Found')

conn.close()










