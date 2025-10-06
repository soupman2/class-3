amount=int(input("enter withdrawal amount: "))

note100=amount//100
note50=(amount%100)//50
note20=((amount%100)%50)//20
note10=(((amount%100)%50)%20)//10
note5=((((amount%100)%50)%20)%10)//5

print("$100 notes:",note100)
print("$50 notes:",note50)
print("$20 notes:",note20)
print("$10 notes:",note10)
print("$5 notes:",note5)