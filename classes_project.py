import random
import sqlite3
import tkinter as tk
import customtkinter
import os
from PIL import Image
import pickle
import time
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

FORMAT = 'utf-8'

# Defining classes:
class question:  # Defining a question class
    def __init__(self, que, rAns, answers):  # Defining the Cons'.
        self.que = que
        self.rAns = rAns
        self.answers = answers  # Is a dictionary.

    def checkAns(self, clientAns, flag_answer, wait_flag):  # Get a question and a answer from the client and return if this is the right answer.
        flag_answer[0] = (clientAns == self.rAns)
        (wait_flag[0]).set(True)

    def load_que(self, tupple):
        self.que = decrypt(tupple[1])
        self.rAns = decrypt(tupple[2])
        self.answers = [decrypt(tupple[3]), decrypt(tupple[4]), decrypt(tupple[5]), decrypt(tupple[6])]
        return self


class categorie:  # Defining a categorie class
    def __init__(self, name, listQue):
        self.name = name
        self.listQue = listQue  # Is a dictionary.
        self.size = len(listQue)
        self.connection = sqlite3.connect('kahoot.db')
        self.cursor = self.connection.cursor()

    def load_cat(self, cat_name):
        self.name = cat_name
        self.cursor.execute("""SELECT * FROM questions WHERE catName = ?""", (encrypt(cat_name), ))
        results = self.cursor.fetchall()
        for tupple in results:
            self.addQue(question("", "", ["", "", "", ""]).load_que(tupple))



    def addQue(self, newQue):  # Get a categorie and a question and add the question to this categorie.
        self.listQue.append(newQue)
        self.size = len(self.listQue)

    def getRanQues(self):  # Get a categorie and return a random questions from this categorie.
        num_ques = random.randint(3, self.size)
        shuffle_list = self.listQue
        random.shuffle(shuffle_list)
        return shuffle_list[:num_ques]

class quiz:
    def __init__(self, admin, quizCode, quizCat, quizQues, players):
        self.admin = admin
        self.quizCode = quizCode
        self.quizCat = quizCat
        self.quizQues = quizQues
        self.players = players
        self.moveFlag = -1
        self.scoringDict = {}

    def addPlayerToQuiz(self, player):
        self.players.append(player)
        self.scoringDict[player.username] = 0

    def removePlayerFromQuiz(self, player):
        self.players.remove(player)


    def brodcastStr(self, string): # פונקציה שמקבלת חידון ומספר שאלה ושולחת את השאלה לכל המשתתפים
        try:
            self.admin.socket.send(encrypt(string))
            if (len(self.players) == 0):
                return
            for player in self.players:
                print(player.username)
                player.socket.send(encrypt(string))

        except:
            print("Brodcast feild")

    def brodcastScoringSystem(self):
        try:
            sendAnItem(self.admin.socket, self.scoringDict)
            if (len(self.players) == 0):
                return
            for player in self.players:
                print(player.username)
                sendAnItem(player.socket, self.scoringDict)

        except:
            print("Brodcast feild")

    def brodcastClose(self):
        try:
            if (len(self.players) == 0):
                return
            for player in self.players:
                print(player.username)
                player.socket.close()

        except:
            print("Brodcast feild")

    def brodcastQue(self, queNum):  # פונקציה שמקבלת חידון ומספר שאלה ושולחת את השאלה לכל המשתתפים
        sendAnItem(self.admin.socket, self.quizQues[queNum])
        if (len(self.players) == 0):
            return
        for player in self.players:
            print(player.username)
            sendAnItem(player.socket, self.quizQues[queNum])





class user:
    def __init__(self, username, socket):
        self.username = username
        self.socket = socket

def findQuizFromQuizes(quizes, code, cat):
    for quiz in quizes:
        if (quiz.quizCode == code) and (quiz.quizCat.name == cat.name):
            return quiz

def findCatFromSystem(system, cat_chosen_str):
    for cat in system:
        if (cat.name == cat_chosen_str):
            return cat

def recvAnItem(client_socket):
    # We will now want the Client to recv. the sequence of questions that will be presented to him.
    # Receive the length of the serialized object
    serialized_length = client_socket.recv(4)
    length = int.from_bytes(serialized_length, byteorder='big')

    # Receive the serialized object
    received_data = b''
    while len(received_data) < length:
        chunk = client_socket.recv(length - len(received_data))
        if not chunk:
            break
        received_data += chunk

    # Deserialize the received data using pickle
    return pickle.loads(received_data)


def sendAnItem(conn, item):
    itemBytes = pickle.dumps(item)

    # Send the length of the serialized object first
    conn.sendall(len(itemBytes).to_bytes(4, byteorder='big'))

    # Send the serialized object over the connection
    conn.sendall(itemBytes)




class MyCheckboxFrame(customtkinter.CTkFrame):
    def __init__(self, master, values):
        super().__init__(master)
        self.values = values
        self.checkboxes = []

        for i, value in enumerate(self.values):
            checkbox = customtkinter.CTkCheckBox(self, text=value)
            checkbox.grid(row=i, column=0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    def get(self):
        checked_checkboxes = []
        for checkbox in self.checkboxes:
            if checkbox.get() == 1:
                checked_checkboxes.append(checkbox.cget("text"))
        return checked_checkboxes



# The part of the encryption:
# Generate a key and IV (Initialization Vector)
key = b'\x04\x03|\xeb\x8dSh\xe0\xc5\xae\xe5\xe1l9\x0co\xca\xb1"\r-Oo\xbaiYa\x1e\xd1\xf7\xa2\xdf'
iv = b'#\xb59\xee\xa7\xc4@n\xe5r\xac\x97lV\xff\xf1'

# Function to encrypt plaintext using AES-CBC
def encrypt(plaintext):
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext.encode(FORMAT)) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return ciphertext

def encrypt_bytes(bytes_data):
    str_data = bytes_data.decode(FORMAT)
    return encrypt(str_data)

# Function to decrypt ciphertext using AES-CBC
def decrypt(ciphertext):
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    decrypted_padded_data = decryptor.update(ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    decrypted_data = unpadder.update(decrypted_padded_data) + unpadder.finalize()
    return decrypted_data.decode(FORMAT)

def decrypt_bytes(bytes_data):
    str_data = decrypt(bytes_data)
    return str_data.encode(FORMAT)