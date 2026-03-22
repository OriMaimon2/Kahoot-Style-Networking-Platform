# Imports --------------
# For the network:
import socket as sk
# For the database part:
import sqlite3 as sq
import hashlib as hb
# Others:
import threading as td
import time
import random
import classes_project as cp
import pickle

# Define constants ------------
HOST = '127.0.0.1'  # Standard loopback IP address (localhost)
PORT = 5001  # Port to listen on (non-privileged ports are > 1023)
FORMAT = 'utf-8'  # Define the encoding format of messages from client-server
ADDR = (HOST, PORT)  # Creating a tuple of IP+PORT


system_name = "Wars,Math,Countries"
quizes = []

# Here all the functions --------------------------------------------
# The function that handle single client
def handle_client1(conn, addr):
    # Database connection:
    dbConn = sq.connect('Kahoot.db')
    cursor = dbConn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS questions 
                      (catName BLOB, queName BLOB, rAns BLOB, ans1 BLOB, ans2 BLOB, ans3 BLOB, ans4 BLOB,
                      CONSTRAINT unique_question UNIQUE (catName, queName))''')

    cursor.execute('''INSERT OR IGNORE INTO questions 
                      VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Wars'), cp.encrypt('When Yom Kippur War started?'), cp.encrypt('1973'), cp.encrypt('1003'), cp.encrypt('1973'), cp.encrypt('2024'), cp.encrypt('512')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                      VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Wars'), cp.encrypt('When WW2 ended?'), cp.encrypt('1945'), cp.encrypt('2020'), cp.encrypt('1973'), cp.encrypt('616'), cp.encrypt('1945')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                        VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Wars'), cp.encrypt('Who is Russia now fighting?'), cp.encrypt('Ukraine'), cp.encrypt('Ukraine'), cp.encrypt('Israel'), cp.encrypt('USA'), cp.encrypt('IRAN')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                        VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Wars'), cp.encrypt('Who won the Vietnam War?'), cp.encrypt('N. Vietnam'), cp.encrypt('French'), cp.encrypt('S. Vietnam'), cp.encrypt('N. Vietnam'), cp.encrypt('USA')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                        VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Wars'), cp.encrypt('Who won the Six-Day War?'), cp.encrypt('Israel'), cp.encrypt('Israel'), cp.encrypt('Egypt'), cp.encrypt('Iraq'), cp.encrypt('Marocco')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                      VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Math'), cp.encrypt('How much is 1 + 3 ?'), cp.encrypt('4'), cp.encrypt('2'), cp.encrypt('0'), cp.encrypt('4'), cp.encrypt('42')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                        VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Math'), cp.encrypt('How much is 21 - 7 ?'), cp.encrypt('14'), cp.encrypt('18'), cp.encrypt('14'), cp.encrypt('17'), cp.encrypt('10')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Math'), cp.encrypt('How much is 3 * 4 ?'), cp.encrypt('12'), cp.encrypt('15'), cp.encrypt('14'), cp.encrypt('3'), cp.encrypt('12')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Math'), cp.encrypt('How much is 35 : 7 ?'), cp.encrypt('5'), cp.encrypt('10'), cp.encrypt('7'), cp.encrypt('5'), cp.encrypt('4')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Math'), cp.encrypt('How much is 3 ^ 2 ?'), cp.encrypt('9'), cp.encrypt('9'), cp.encrypt('7'), cp.encrypt('3'), cp.encrypt('1')))

    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Countries'), cp.encrypt('What is the biggest city at Israel?'), cp.encrypt('Jerusalem'), cp.encrypt('Ramat-Gan'), cp.encrypt('Sderot'), cp.encrypt('Tel-Aviv'), cp.encrypt('Jerusalem')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Countries'), cp.encrypt('What is the capital city of the USA?'), cp.encrypt('Washington, D.C'), cp.encrypt('Washington, D.C'), cp.encrypt('New York'), cp.encrypt('San Diego'), cp.encrypt('Los Angeles')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Countries'), cp.encrypt('Where is the British Royal Palace located?'), cp.encrypt('London'), cp.encrypt('Manchester'), cp.encrypt('London'), cp.encrypt('Edinburgh'), cp.encrypt('Birmingham')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Countries'), cp.encrypt('What is the largest country in the world?'), cp.encrypt('Russia'), cp.encrypt('Russia'), cp.encrypt('India'), cp.encrypt('Egypt'), cp.encrypt('French')))
    cursor.execute('''INSERT OR IGNORE INTO questions 
                                                          VALUES (?, ?, ?, ?, ?, ?, ?)''', (cp.encrypt('Countries'), cp.encrypt('What continent is China on?'), cp.encrypt('Asia'), cp.encrypt('Antarctica'), cp.encrypt('Europe'), cp.encrypt('N. America'), cp.encrypt('Asia')))

    dbConn.commit()

    # The database for the log-in system:
    liConn = sq.connect("userdata.db")
    liCur = liConn.cursor()

    liCur.execute('''CREATE TABLE IF NOT EXISTS users 
                     (userName BLOB, userPass BLOB, CONSTRAINT unique_user UNIQUE (userName, userPass))''')
    liConn.commit()

    try:

        flagSignIn = '0'
        while flagSignIn == '0':
            getMess_flag = '1'
            SignInOrRegister = conn.recv(16)
            SignInOrRegister = cp.decrypt(SignInOrRegister)
            if SignInOrRegister == 'Sign In':
                conn.send(cp.encrypt(getMess_flag))
                username_enc = conn.recv(16)  # Receiving from client his username
                username = cp.decrypt(username_enc)
                conn.send(cp.encrypt(getMess_flag))
                userPass_enc = conn.recv(16)  # Receiving from client his username
                flagSignIn = checkIfUserAtDataBase(username_enc, userPass_enc, liConn)
                conn.send(cp.encrypt(flagSignIn))
                conn.recv(16)

            else:
                conn.send(cp.encrypt(getMess_flag))
                username_enc = conn.recv(16)  # Receiving from client his username
                username = cp.decrypt(username_enc)
                conn.send(cp.encrypt(getMess_flag))
                userPass_enc = conn.recv(16)  # Receiving from client his username
                liCur.execute('''INSERT OR IGNORE INTO users (userName, userPass) 
                                       VALUES (?, ?)''', (username_enc, userPass_enc))
                liConn.commit()
                flagSignIn = '1'


        user = cp.user(username=username, socket=conn)
        conn.send(cp.encrypt(system_name))  # Sending to the client the categories that the system have.
        ClientStatus = conn.recv(1024)  # Receiving from client if he Player or Admin.
        ClientStatus = cp.decrypt(ClientStatus)
        cat_chosen_name = conn.recv(1024)  # Receiving from client the name of the category he chose
        cat_chosen_name = cp.decrypt(cat_chosen_name)
        cat_chosen = cp.categorie("", [])
        cat_chosen.load_cat(cat_chosen_name)
        #  Now the server has the name of the client, whether he is a player or manager, and which category he chose.

        if (ClientStatus == 'Admin'):
            quizCode = ''.join(random.choices('0123456789', k=6))  # Make a random quizCode
            conn.send(cp.encrypt(quizCode))  # Sending to the client the code of his quiz.
            quizQues = cat_chosen.getRanQues()  # Get a random seq. of que. from the chosen categorie
            AdminQuiz = cp.quiz(user, quizCode, cat_chosen, quizQues, [])  # Creat a new quiz for the admin.
            quizes.append(AdminQuiz)
            flag = AdminQuiz.admin.socket.recv(16)
            flag = cp.decrypt(flag)
            # At this point the server has already opened its own quiz admin.

            numQuesValue = len(AdminQuiz.quizQues)  # Number of questions that will be in the quiz
            numQuesString = str(numQuesValue)  # Number of questions that will be in the quiz at a 'String' type.
            AdminQuiz.brodcastStr(numQuesString)
            for i in range(numQuesValue): #הגעתי עד כאן

                flag = AdminQuiz.admin.socket.recv(1024).decode(FORMAT)
                if i >= 1:
                    AdminQuiz.brodcastScoringSystem()  # Send to all part. the update scoring system.
                    flag = AdminQuiz.admin.socket.recv(1024).decode(FORMAT)
                if (flag == '1'):
                    AdminQuiz.brodcastQue(i)


        else:  # I mean, if (ClientStatus == 'Player'):
            code = conn.recv(16)  # Get the quiz code that the Player entered.
            code = cp.decrypt(code)
            PlayerQuiz = cp.findQuizFromQuizes(quizes, code,
                                               cat_chosen)  # Find the quiz that the player wanted to join.
            PlayerQuiz.addPlayerToQuiz(user)  # Adds the user to the list of quiz participants
            while True:
                currentPoints = conn.recv(16)
                currentPoints = cp.decrypt(currentPoints)
                PlayerQuiz.scoringDict.update({user.username: int(currentPoints)})  # Update the scoring system
                PlayerQuiz.scoringDict = dict(sorted(PlayerQuiz.scoringDict.items(), key=lambda item: item[1], reverse=True)) # Sort the dictionary by values in descending order


    except:
        print("Close connection")
        if (ClientStatus == 'Admin'):
            print("Admin left")
            AdminQuiz.brodcastClose()

        else:
            print("Player left")
            PlayerQuiz.removePlayerFromQuiz(user)  # Romoves the user to the list of quiz participants
        dbConn.commit()
        dbConn.close()
        liConn.commit()
        liConn.close()



def checkIfUserAtDataBase(username, userPass, liConn):
    try:
        siCur = liConn.cursor()
        siCur.execute("SELECT * FROM users WHERE userName = ? AND userPass = ?", (username, userPass))
        result = siCur.fetchone()
        if result:

            return '1'
        else:
            return '0'
    except:
        print("Faild")
        return '0'


# The function that start the server operation:
def start_server():
    server_socket.bind(ADDR)  # binding socket with specified IP+PORT tuple
    print(f"[LISTENING] server is listening on {HOST}")
    server_socket.listen()  # Server is open for connections

    while True:
        print(f"[ACTIVE CONNECTIONS] {td.activeCount() - 1}\n")  # printing the amount of threads working
        connection, address = server_socket.accept()

        thread = td.Thread(target=handle_client1, args=(connection, address))  # Creating new Thread object.
        # Passing the handle func and full address to thread constructor
        thread.start()  # Starting the new thread (<=> handling new client)


# Main -----------------------------------------
if __name__ == '__main__':
    server_socket = sk.socket(sk.AF_INET, sk.SOCK_STREAM)  # Opening Server socket

    print("[STARTING] server is starting...")
    start_server()  # Start the server operation
    print("THE END!")



