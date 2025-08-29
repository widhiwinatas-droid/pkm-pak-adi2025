from collections import Counter
import time
import random
import numpy as np

import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate('a.json')
firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://tanam-a2822-default-rtdb.firebaseio.com' 
    })
ref = db.reference('data_tabel/agustus') 


list = []
while True :
    for i in range(1):
            random_binary_digit1 = random.randint(0, 1)
            random_binary_digit2 = random.randint(0, 1)
            random_binary_digit3 = random.randint(0, 1)
            random_binary_digit4 = random.randint(0, 1)


            xyz = np.argmax(np.array([random_binary_digit1,random_binary_digit2,random_binary_digit3,random_binary_digit4]))
            '''
            print([random_binary_digit1,random_binary_digit2,random_binary_digit3,random_binary_digit4])
            print(np.argmax(np.array([random_binary_digit1,random_binary_digit2,random_binary_digit3,random_binary_digit4])))'''



            if xyz == 1 :
                x1 = 'aple'
                list.append(x1)
            elif xyz == 2 :
                x2 = 'ok'
                list.append(x2)
            elif xyz == 3 :
                x3 = 'okk'
                list.append(x3)
           
            time.sleep(1)
            item_counts = Counter(list)
            #print(item_counts)  
           
            aple= item_counts['aple']
            ok  = item_counts['ok']
            okk = item_counts['okk']
            #print(aple,ok,okk)


            '''ref.update({'a': aple})
            ref.update({'b': ok})
            ref.update({'c': okk})'''

            data_array = np.array([0,0,1,0])
            argmax_result = np.argmax(data_array)
            print("data max",argmax_result)
            char_to_send = chr(argmax_result + ord('0')) 
            print(char_to_send)
            
            '''# 4. Send Data
            try:
                # Sending as an encoded string (if using Option A)
                ser.write(char_to_send.encode('ascii'))
                print(f"Sent character: {char_to_send}")'''
            