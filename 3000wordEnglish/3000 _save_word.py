#flash card
#ran คือ random
import random
#สร้างFlashCard
#คำศัพท์วันที่1
def engday1():
	day1 = ['a','abandon' , 'ability','able','abode','abolish','abort','abortion','about','above','abroad','absence','absent','absolute','absorb']
	ran_day1 = random.choice(day1)
	print(ran_day1)
	return ran_day1


#ระบบเล่นFlashcard 1 แต่งประโยค
disable_while = False
running = True
while disable_while:
	#-----------------------ใส่ฟังก์ชั่น
	ran_day1 = engday1()
	#-----------------------
	
	#แต่งประโยค
	sentence = input("Making sentence :")
	#ระบบออกลูป
	if sentence == "n":
		running = False

#ระบบเล่น Flashcard 2 จำคำศัพท์
while running:
	#-----------------------ใส่ฟังก์ชั่น
	ran_day1 = engday1()
	#-----------------------
	
	#จำคำศัพท์
	
