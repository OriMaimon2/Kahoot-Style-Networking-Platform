# Imports
import socket as sk
import threading
import threading as td
from socket import socket
from tkinter.ttk import Treeview
import classes_project as cp
import tkinter as tk
import customtkinter
import os
from PIL import Image
import time
from tkinter import ttk
import pickle
import tkthread

# Define constants
HOST = '127.0.0.1'  # The server's hostname or IP address
PORT = 5001  # The port used by the server
FORMAT = 'utf-8'
ADDR = (HOST, PORT)  # Creating a tuple of IP+PORT

# GIU -----------
customtkinter.set_appearance_mode("System")  # Modes: system (default), light, dark
customtkinter.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

# images: Blocks, Logo etc..
image_path = os.path.join(os.path.dirname(os.path.realpath(__file__)),
                          r"C:\Users\User\PycharmProjects\python_FinalProject_Computer_Networks_and_Internet_1\images")
logo_image = customtkinter.CTkImage(Image.open(os.path.join(image_path, "Kahoot_Logo.png")), size=(300, 80))
blocks_size = (250, 90)
orange_block = customtkinter.CTkImage(Image.open(os.path.join(image_path, "orange_block.jpg")), size=blocks_size)
red_block = customtkinter.CTkImage(Image.open(os.path.join(image_path, "red_block.jpg")), size=blocks_size)
green_block = customtkinter.CTkImage(Image.open(os.path.join(image_path, "green_block.jpg")), size=blocks_size)
blue_block = customtkinter.CTkImage(Image.open(os.path.join(image_path, "blue_block.jpg")), size=blocks_size)
color_blocks = [orange_block, red_block, green_block, blue_block]
x_block = [-150, 150, -150, 150]
y_block = [60, 60, -60, -60]
color = ["orange", "red", "green", "blue"]


global status


# Here all the functions
def on_closing(app):
    app.destroy()
    client_socket.close()


# The function that start the server operation:
def start_client():  # The first frame of the app

    client_socket.connect((HOST, PORT))  # Connecting to server's socket

    app = customtkinter.CTk()  # create CTk window like you do with the Tk window
    app.protocol("WM_DELETE_WINDOW", lambda: on_closing(app))
    app.geometry("800x500")
    # Use CTkButton instead of tkinter Button
    start_button = customtkinter.CTkButton(master=app, text="", command=lambda: userLogIn(app), width=400, height=100,
                                           image=logo_image, fg_color="white")

    start_button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)
    app.mainloop()



def userLogIn(app):
    # Creating the frame:
    frame = customtkinter.CTkFrame(master=app)
    frame.pack(pady=0, padx=0, fill="both", expand=True)

    # Creating the Checkbox for the categories:
    SignInOrRegisterBox = cp.MyCheckboxFrame(frame, ["Sign In",
                                                     "Register"])
    SignInOrRegisterBox.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, x=0, y=0)
    titleSignInOrRegister = customtkinter.CTkLabel(frame, text="Please choose 1 option:", font=("Arial", 20))
    titleSignInOrRegister.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-150)
    # Creating a button for to move to the next frame:
    next_button = customtkinter.CTkButton(master=frame, text="NEXT",
                                          command=lambda: SignInOrRegister(SignInOrRegisterBox.get(), frame, app), width=100,
                                          height=20)
    next_button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=100)


def SignInOrRegister(SignInOrRegister_str, frame, app):
    if SignInOrRegister_str[0] == "Sign In":
        userSignIn(frame, app)
    else:
        userRegisterIn(frame, app)


def userRegisterIn(app, app1):  # The secend frame of the app
    user_Register_frame = customtkinter.CTkFrame(master=app)
    user_Register_frame.pack(fill="both", expand=True)

    # The title for the frame:
    title_Register_frame = customtkinter.CTkLabel(user_Register_frame, text="--Register--", font=("Arial", 20))
    title_Register_frame.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-180)
    # The title for the frame:
    title_enterName_Register_frame = customtkinter.CTkLabel(user_Register_frame, text="Please enter your user name:",
                                                            font=("Arial", 20))
    title_enterName_Register_frame.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-120)

    # The widget that will get the code from the user:
    entry_username = tk.Entry(user_Register_frame, width=6, font=("Arial", 40))
    entry_username.place(x=0, y=-90, relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

    # The title for the frame:
    title_enterPass_Register_frame = customtkinter.CTkLabel(user_Register_frame, text="Please enter your password:",
                                                            font=("Arial", 20))
    title_enterPass_Register_frame.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=0)

    # The widget that will get the code from the user:
    entry_password = tk.Entry(user_Register_frame, width=6, font=("Arial", 40))
    entry_password.place(x=0, y=70, relx=0.5, rely=0.5, anchor=customtkinter.CENTER)


    # The 'REGISTER' button:
    next_button_UserRegister = customtkinter.CTkButton(master=user_Register_frame, text="REGISTER",
                                                       command=lambda: registerBeforeCatFrame(user_Register_frame,
                                                                                              entry_username.get(),
                                                                                              entry_password.get(), app1),
                                                       width=200, height=40, font=("Arial", 20))
    next_button_UserRegister.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=150)




def userSignIn(app, app1):
    user_SignIn_frame = customtkinter.CTkFrame(master=app)
    user_SignIn_frame.pack(fill="both", expand=True)

    # The title for the frame:
    title_SignIn_frame = customtkinter.CTkLabel(user_SignIn_frame, text="--Sign In--", font=("Arial", 20))
    title_SignIn_frame.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-180)

    # The title for the frame:
    title_enterName_SignIn_frame = customtkinter.CTkLabel(user_SignIn_frame, text="Please enter your user name:",
                                                          font=("Arial", 20))
    title_enterName_SignIn_frame.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-120)

    # The widget that will get the code from the user:
    entry_username = tk.Entry(user_SignIn_frame, width=6, font=("Arial", 40))
    entry_username.place(x=0, y=-90, relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

    # The title for the frame:
    title_enterPass_SignIn_frame = customtkinter.CTkLabel(user_SignIn_frame, text="Please enter your password:",
                                                          font=("Arial", 20))
    title_enterPass_SignIn_frame.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=0)

    # The widget that will get the code from the user:
    entry_password = tk.Entry(user_SignIn_frame, width=6, font=("Arial", 40))
    entry_password.place(x=0, y=70, relx=0.5, rely=0.5, anchor=customtkinter.CENTER)


    # The 'SIGN IN' button:
    next_button_UserSignIn = customtkinter.CTkButton(master=user_SignIn_frame, text="SIGN IN",
                                                     command=lambda: signInBeforeCatFrame(user_SignIn_frame,
                                                                                          entry_username.get(),
                                                                                          entry_password.get(), app1),
                                                     width=200, height=40, font=("Arial", 20))
    next_button_UserSignIn.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=150)


def signInBeforeCatFrame(frame, username, userpass, app):
    client_socket.send(cp.encrypt("Sign In"))
    flag1 = client_socket.recv(16)  # wait to get a flag from the server that he goted the "Sign In"
    flag1 = cp.decrypt(flag1)
    if flag1 != '1':
        on_closing(frame)
    client_socket.send(cp.encrypt(username))  # Sending the username to the Server
    flag1 = client_socket.recv(16)  # wait to get a flag from the server that he goted the "Sign In"
    flag1 = cp.decrypt(flag1)
    print("Username send correctly")
    client_socket.send(cp.encrypt(userpass))  # Sending the user password to the Server
    IsTheUserSignBefore = client_socket.recv(16)
    IsTheUserSignBefore = cp.decrypt(IsTheUserSignBefore)
    # Add user to te data base
    if IsTheUserSignBefore == '1':
        print("Log in succes!")
        client_socket.send(cp.encrypt('1'))
        cat_frame(frame, username, app)
    else:
        print("You need to register first!")
        client_socket.send(cp.encrypt('1'))
        userLogIn(frame)


def registerBeforeCatFrame(frame, username, userpass, app):
    client_socket.send(cp.encrypt("Register"))
    flag1 = client_socket.recv(16)  # wait to get a flag from the server that he goted the "Sign In"
    flag1 = cp.decrypt(flag1)
    if flag1 != '1':
        on_closing(frame)
    client_socket.send(cp.encrypt(username))  # Sending the username to the Serverer
    flag1 = client_socket.recv(16)  # wait to get a flag from the server that he goted the "Sign In"
    flag1 = cp.decrypt(flag1)
    if flag1 != '1':
        on_closing(frame)
    client_socket.send(cp.encrypt(userpass))  # Sending the user password to the Server
    # Add user to te data base
    cat_frame(frame, username, app)


def cat_frame(user_log_in_frame, username, app):  # The third frame
    # client_socket.send(username.encode(FORMAT)) # Sending the username to the Server
    system_names = client_socket.recv(2048)
    system_names = cp.decrypt(system_names)
    print(system_names, "\n")
    categories = []
    category = ""
    for letter in system_names:
        if letter != ",":
            category += letter
        else:
            categories.append(category)
            category = ""
    categories.append(category)

    # Now the client have the catogries names.
    # Creating the frame:
    frame = customtkinter.CTkFrame(master=user_log_in_frame)
    frame.pack(pady=0, padx=0, fill="both", expand=True)

    # Creating the Checkbox for the categories:
    CatCheckbox = cp.MyCheckboxFrame(frame,
                                     categories)  # כאן צריך להוסיף שורה של קבלה מהשרת את המילון הזה ולהכניס אותו כמשתנה
    CatCheckbox.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, x=0, y=80)

    # Creating the Checkbox for choosing to be an admin or a player:
    PlayerOrAdmin = cp.MyCheckboxFrame(frame, ["Player",
                                               "Admin"])  # כאן צריך להוסיף שורה של קבלה מהשרת את המילון הזה ולהכניס אותו כמשתנה
    PlayerOrAdmin.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, x=0, y=-100)

    # Creating a button for to move to the next frame:
    next_button = customtkinter.CTkButton(master=frame, text="NEXT",
                                          command=lambda: quiz_function(CatCheckbox.get(), PlayerOrAdmin.get(), frame, app),
                                          width=100, height=20)
    next_button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=200)

    # The titles for the frame:
    title_CatChoose = customtkinter.CTkLabel(frame, text="Which category would you like? (please choose one)",
                                             font=("Arial", 17))
    title_CatChoose.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

    title_AdminOrPlayer = customtkinter.CTkLabel(frame, text="What role would you like? (please choose one)",
                                                 font=("Arial", 17))
    title_AdminOrPlayer.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-170)


def quiz_function(cat_chosen_list, PlayerOrAdmin_list,frame, app):
    # The fourth frame: For player: Enter quiz code and join, For admin: show his quis code and start the quiz
    client_socket.send(
        cp.encrypt(PlayerOrAdmin_list[0]))  # Sending to the Server if the client is a Player or Admin (Status).
    cat_chosen_str = cat_chosen_list[0]
    global status
    status = PlayerOrAdmin_list[0]
    client_socket.send(cp.encrypt(cat_chosen_str))  # Send to the server the cat. that was chosen.

    if (PlayerOrAdmin_list[0] == 'Player'):
        # Destory all the widgets from the last frame
        for widget in frame.winfo_children():
            widget.destroy()

        # Made a new frame for the log into the quiz:
        quiz_log_in_frame = customtkinter.CTkFrame(master=frame)
        quiz_log_in_frame.pack(fill="both", expand=True)

        # The title for the frame:
        title_log_in = customtkinter.CTkLabel(quiz_log_in_frame, text="Please enter the quiz code:", font=("Arial", 20))
        title_log_in.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-150)

        # The widget that will get the code from the user:
        entry_code = tk.Entry(quiz_log_in_frame, width=10, font=("Arial", 40))
        entry_code.place(x=0, y=0, relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

        # The 'JOIN' button:
        join_button_LogIn = customtkinter.CTkButton(master=quiz_log_in_frame, text="JOIN",
                                                    command=lambda: WaitForAdminToStart(cat_chosen_list,
                                                                                        entry_code.get(),
                                                                                        quiz_log_in_frame, app), width=200,
                                                    height=40, font=("Arial", 20))
        join_button_LogIn.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=150)

    else:  # if (PlayerOrAdmin_list[0] == 'Admin'):
        # Destory all the widgets from the last frame
        try:
            for widget in frame.winfo_children():
                widget.destroy()
        except:
            on_closing(frame)

        # Made a new frame for the waiting for players to join:
        waiting_frame = customtkinter.CTkFrame(master=frame)
        waiting_frame.pack(fill="both", expand=True)

        # The title for the frame:
        title_waiting = customtkinter.CTkLabel(waiting_frame, text="Your quiz code is:", font=("Arial", 20))
        title_waiting.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-150)

        code = client_socket.recv(16)
        code = cp.decrypt(code)
        # The widget that will get the code from the user:
        title_code = customtkinter.CTkLabel(waiting_frame, text=code, font=("Arial", 30))
        title_code.place(x=0, y=0, relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

        # The 'START' button:
        start_button_waiting = customtkinter.CTkButton(master=waiting_frame, text="START",
                                                       command=lambda: quiz_function_admin(cat_chosen_list,
                                                                                           waiting_frame), width=200,
                                                       height=40, font=("Arial", 20))
        start_button_waiting.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=150)


def WaitForAdminToStart(cat_chosen_list, code, log_in_frame, app):
    client_socket.send(cp.encrypt(code))  # Sending the quiz code that the player enter to the Server
    # Receive the number of questions that will be in the quiz:
    numQuesString = client_socket.recv(16)
    numQuesString = cp.decrypt(numQuesString)
    numQuesValue = int(numQuesString)
    quiz_function_player(cat_chosen_list, code, log_in_frame, numQuesValue, app)


def quiz_function_player(cat_chosen_list, code, log_in_frame,numQuesValue, app):
    # The Fifth frame. For player - The quiz with the questions...

    current_frame = log_in_frame
    points = [0]
    wait_flag_value_sc = tk.BooleanVar()  # a flag that will be eqe. to True when a button press
    wait_flag_sc = [wait_flag_value_sc]
    (wait_flag_sc[0]).set(False)
    for i in range(numQuesValue):
        try:
            for i in range(numQuesValue):
                if i >= 1:
                    scoringDict = cp.recvAnItem(client_socket)
                    (wait_flag_sc[0]).set(False)

                    try:
                        for widget in current_frame.winfo_children():
                            widget.destroy()  # Destory all the widgets from the last frame
                    except:
                        return
                    scoring_frame = customtkinter.CTkFrame(master=current_frame)  # Create the new frame
                    scoring_frame.pack(fill="both", expand=True)

                    title_scoring = customtkinter.CTkLabel(scoring_frame,
                                                               text="The score of the players at the moment:",
                                                               font=("Arial", 20))  # Add the question itself as a title
                    title_scoring.pack()
                    scoringTablePresent(scoring_frame, scoringDict)
                    current_que = []
                    scoring_thread = td.Thread(target=func,
                                                   args=(current_que, wait_flag_sc))  # Creating new Thread object.

                    scoring_thread.start()
                    scoring_frame.wait_variable(wait_flag_sc[0])
                    current_que = current_que[0]
                if i == 0:
                    current_que = cp.recvAnItem(client_socket)
                    (wait_flag_sc[0]).set(True)
                if i < numQuesValue - 1:
                    print(current_que.que)
                    current_frame = que_presentPlayer(current_que, current_frame, points)
                    client_socket.send(cp.encrypt(str(points[0])))
                    print(points[0])
                else:
                    title_scoring.destroy()
                    title_scoring = customtkinter.CTkLabel(scoring_frame,
                                                               text=f"The End, this was fun! The winner is {next(iter(scoringDict))}",
                                                               font=("Arial", 20))  # Add the question itself as a title
                    title_scoring.pack()
                    scoring_frame.mainloop()


        except:
            on_closing(app)

    print("The total points are: ", points[0])


def func(current_que, wait_flag_sc):
    current_que.append(cp.recvAnItem(client_socket))
    (wait_flag_sc[0]).set(True)


def quiz_function_admin(cat_chosen_list, frame):  # The Fifth frame. For admin - Control the quiz flow
    current_frame = frame
    flag = '1'
    # Receive the number of questions that will be in the quiz:
    client_socket.send(cp.encrypt(flag))
    numQuesString = client_socket.recv(16)
    numQuesString = cp.decrypt(numQuesString)
    numQuesValue = int(numQuesString)
    print(numQuesString)

    for i in range(numQuesValue):  # הגעתי עד לכאן בהצפנה
        try:
            client_socket.send(flag.encode(FORMAT))  # Send to the server that he need to change qustion/start the game.
            if i >= 1:
                scoringDict = cp.recvAnItem(client_socket)  # צריך להדפיס למסך
                current_frame = scoring_presentAdmin(scoringDict, current_frame)
                client_socket.send(flag.encode(FORMAT))
                print(scoringDict.items())
            if i < numQuesValue - 1:
                print("Sending succse")
                current_que = cp.recvAnItem(client_socket)
                current_frame = que_presentAdmin(current_que, current_frame)
            else:

                try:
                    for widget in current_frame.winfo_children():
                        widget.destroy()  # Destory all the widgets from the last frame
                except:
                    return
                scoring_frame = customtkinter.CTkFrame(master=current_frame)  # Create the new frame
                scoring_frame.pack(fill="both", expand=True)

                title_scoring = customtkinter.CTkLabel(scoring_frame,
                                                       text=f"The End, this was fun! The winner is {next(iter(scoringDict))}",
                                                       font=("Arial", 20))  # Add the question itself as a title
                title_scoring.pack()
                scoringTablePresent(scoring_frame, scoringDict)
                scoring_frame.mainloop()



        except:
            print("Error")

        # Waiting to the admin to press the next button...

    print("FINISH!")


def que_presentPlayer(que, current_frame, points):  # The questions frames that will appear doring the quiz.
    try:
        for widget in current_frame.winfo_children():
            widget.destroy()  # Destory all the widgets from the last frame
    except:
        return

    que_frame = customtkinter.CTkFrame(master=current_frame)  # Create the new frame
    que_frame.pack(fill="both", expand=True)

    title_que = customtkinter.CTkLabel(que_frame, text=que.que,
                                       font=("Arial", 20))  # Add the question itself as a title
    title_que.pack()

    wait_flag_value = tk.BooleanVar()  # a flag that will be eqe. to True when a button press
    wait_flag = [wait_flag_value]
    (wait_flag[0]).set(False)

    time_left = [30]
    timer_label = customtkinter.CTkLabel(master=que_frame, text=f"Time left:\n {str(time_left[0])}", font=("Arial", 24))
    timer_label.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=180)

    timer_thread = td.Thread(target=start_timer,
                             args=(time_left, timer_label, wait_flag))  # Creating new Thread object.

    timer_thread.start()

    flag_answer = [True]  # a flag that eqe. True if the player answer the right que. and false otherwise.

    # Buttons
    for i in range(4):
        ans_present(que_frame, que, i, flag_answer, wait_flag)

    que_frame.wait_variable(wait_flag[0])  # Wait for the client to press a button

    if flag_answer[0]: points[0] += time_left[
        0]  # If the client answer the right question, he get points dep. on the time he answerd.

    return que_frame


def ans_present(que_frame, que, i, flag_answer,wait_flag):
    # A function that responsable to present each answer with the block at the correct color and position.
    color_button = customtkinter.CTkButton(master=que_frame, text="",
                                           command=lambda: que.checkAns(que.answers[i], flag_answer, wait_flag),
                                           width=150, height=50, image=color_blocks[i])
    color_button.place(x=x_block[i], y=y_block[i], relx=0.5, rely=0.5, anchor=customtkinter.CENTER)

    title_ans = customtkinter.CTkLabel(que_frame, text=que.answers[i] + " ", font=("Arial", 16), fg_color=color[i])
    title_ans.place(x=x_block[i], y=y_block[i], relx=0.5, rely=0.5, anchor=customtkinter.CENTER)


def que_presentAdmin(que, current_frame):  # The questions frames that will appear doring the quiz.
    try:
        for widget in current_frame.winfo_children():
            widget.destroy()  # Destory all the widgets from the last frame
    except:
        return
    que_frame = customtkinter.CTkFrame(master=current_frame)  # Create the new frame
    que_frame.pack(fill="both", expand=True)

    title_que = customtkinter.CTkLabel(que_frame, text=que.que,
                                       font=("Arial", 20))  # Add the question itself as a title
    title_que.pack()

    wait_flag_value = tk.BooleanVar()  # a flag that will be eqe. to True when a button press
    wait_flag = [wait_flag_value]
    (wait_flag[0]).set(False)

    NextQuestion_button = customtkinter.CTkButton(master=que_frame, text="Next Question",
                                                  command=lambda: (wait_flag[0]).set(True), width=200, height=40,
                                                  font=("Arial", 20))
    NextQuestion_button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-150)

    time_left = [30]
    timer_label = customtkinter.CTkLabel(master=que_frame, text=f"Time left:\n {str(time_left[0])}", font=("Arial", 24))
    timer_label.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=180)

    timer_thread = td.Thread(target=start_timer,
                             args=(time_left, timer_label, wait_flag))  # Creating new Thread object.

    timer_thread.start()

    # Blocks
    for i in range(4):
        block_present(que_frame, que, i)

    que_frame.wait_variable(wait_flag[0])  # Wait for the client to press a button

    return que_frame


def scoring_presentAdmin(scoringDict, current_frame):
    try:
        for widget in current_frame.winfo_children():
            widget.destroy()  # Destory all the widgets from the last frame
    except:
        return
    scoring_frame = customtkinter.CTkFrame(master=current_frame)  # Create the new frame
    scoring_frame.pack(fill="both", expand=True)

    title_scoring = customtkinter.CTkLabel(scoring_frame, text="The score of the players at the moment:",
                                           font=("Arial", 20))  # Add the question itself as a title
    title_scoring.pack()

    wait_flag_value = tk.BooleanVar()  # a flag that will be eqe. to True when a button press
    wait_flag = [wait_flag_value]
    (wait_flag[0]).set(False)

    Next_button = customtkinter.CTkButton(master=scoring_frame, text="Next Question",
                                          command=lambda: (wait_flag[0]).set(True), width=200, height=40,
                                          font=("Arial", 20))
    Next_button.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER, y=-150)

    scoringTablePresent(scoring_frame, scoringDict)

    scoring_frame.wait_variable(wait_flag[0])  # Wait for the client to press a button

    return scoring_frame


def scoring_presentPlayer(scoringDict, current_frame, wait_flag_sc):
    try:
        for widget in current_frame.winfo_children():
            widget.destroy()  # Destory all the widgets from the last frame
    except:
        return
    scoring_frame = customtkinter.CTkFrame(master=current_frame)  # Create the new frame
    scoring_frame.pack(fill="both", expand=True)

    title_scoring = customtkinter.CTkLabel(scoring_frame, text="The score of the players at the moment:",
                                           font=("Arial", 20))  # Add the question itself as a title
    title_scoring.pack()
    scoringTablePresent(scoring_frame, scoringDict)
    scoring_frame.wait_variable(wait_flag_sc[0])
    # scoring_frame.mainloop()
    return scoring_frame


def scoringTablePresent(scoring_frame, scoringDict):
    table: Treeview = ttk.Treeview(scoring_frame)
    table["columns"] = ("Player Name", "Total Points")
    table.heading("#0", text="Serial")
    table.heading("Player Name", text="Player Name")
    table.heading("Total Points", text="Total Points")
    i = 0
    for key in scoringDict:
        i += 1
        table.insert("", "end", text=str(i), values=(key, scoringDict[key]))

    table.place(relx=0.5, rely=0.5, anchor=customtkinter.CENTER)


def start_timer(time_left, timer_label, wait_flag):  # Function responsible for implementing the stopwatch
    if time_left[0] <= 0:
        (wait_flag[0]).set(True)
    else:
        try:
            while time_left[0] >= 1:
                time_left[0] -= 1
                try:
                    if timer_label.winfo_exists():  # Checks if the widget dont been destroyed.
                        timer_label.configure(text=f"Time left: {time_left[0]} seconds")
                        time.sleep(1)

                    else:
                        break
                except Exception as e:
                    raise e

        except:
            print("Good Bye")
    (wait_flag[0]).set(True)


def block_present(que_frame, que, i):
    color_label = customtkinter.CTkLabel(master=que_frame, text=que.answers[i] + " ", font=("Arial", 16),
                                         fg_color=color[i], width=150, height=50, image=color_blocks[i])
    color_label.place(x=x_block[i], y=y_block[i], relx=0.5, rely=0.5, anchor=customtkinter.CENTER)


# Main
if __name__ == '__main__':
    IP = sk.gethostbyname(sk.gethostname())
    client_socket: socket = sk.socket(sk.AF_INET, sk.SOCK_STREAM)

    print("[CLIENT] Started running")
    start_client()
    print("\nGoodbye client:)")






