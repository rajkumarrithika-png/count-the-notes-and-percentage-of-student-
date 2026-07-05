amount =int(input("Enter the amount:"))
notes100 =amount//100 
notes50 =(amount%100)//50 
notes20 =((amount%100)%50)//20 
notes10 =((amount%100)%50)%20//10
print("100 notes:", notes100)
print("50 notes:", notes50)
print("20 notes:", notes20)
print("10 notes:", notes10)