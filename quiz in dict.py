quiz={1:{"Q no": "what is the capital of pakistan", "option":["a: karachi","b: islamabad", "c: lahore" , "d:none"],"correct option":"b"},
      2:{"Q no": "what is the largest ocean of world", "option":["a: atlantic","b: pacific", "c: indian" , "d:none"],"correct option":"b"},
      3:{"Q no": "what is the tallest  mountain  of world", "option":["a: K2","b: m.everest", "c: alps" , "d:none"],"correct option":"b"},
      4:{"Q no": "what is the capital of france", "option":["a: rome","b: paris", "c: lahore" , "d:none"],"correct option":"b"},
      5:{"Q no": "how many continent are there ", "option":["a: 5","b: 7", "c: 10" , "d:none"],"correct option":"b"}}
mark=0
for i in range (5):
    print(quiz[i+1]["Q no"])
    print(quiz[i+1].get("option"))
    
    user_input=input("enter your choice :")
    if user_input==quiz[i+1]["correct option"]:
        print("correct option")
        mark+=10
print("ur total marks are", mark, "from 50")