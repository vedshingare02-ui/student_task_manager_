import mysql.connector

# def get_db_connection():
#     connection = mysql.connector.connect(
#         host = 'gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
#         user = '2www1BRDRg4Wsiv.root',
#         password = '44XHAICYLKCfzgJi',
#         database = 'student_task_manager02',
#         port = 4000
#     )
#     return connection 




def get_db_connection():
    connection = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = 'ved123',
        database = 'student_task_manager02'
    )
    return connection 