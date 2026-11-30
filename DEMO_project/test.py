#update 2 แก้ไข ให้ shell อ่านง่ายขึ้นทำให้เล่นเกมมได้ง่ายขึ้น
#update3 เพิ่มระบบ เงิน แก้ไข drawมอนเตอร์สวนกลับเวลาคำนวนแล้วว่าตาย และระบบเช็คดาต้า
#หมายเหตุpatch 3 มอนเตอร์ ยังโจมตีดาเมจเท่าเดิม
#update4 สร้างหน้าต่างเมนู เพิ่มระบบ ร้านค้า2อย่าง ดาบและโล่ ในการซื้ออาวุธหรือของสวมใส่ช่วยให้ได้ ค่า status มากขึ้น แก้ไขระบออกเกม  หมายเหตุ ระบบรานค้าตอนนี้ยังเป็นแบบระบบ if เงื่อไขอยู่ยังไม่มีการสร้างฟังก์ชั่น
import random

print("START GAME!!!")

def player():
	critical_dmg = 1
	score = 0
	attack = 10
	ply_money = 200
	ply_data = {'name':input("your name :") , 'attack':attack , 'hp':100, 'critical':critical_dmg,'score':score,'money':ply_money}
	return ply_data
	print(ply_data)


def monster():
	name = ['oogba' , 'royal' , 'oahit']
	ran_name_mons = random.choice(name)
	mons_data = {'name':ran_name_mons,'attack':10 ,'hp':100 }
	print(mons_data)
	return mons_data
	
#สินค้า----------------------------------------------------------------------------------------------
Sword = {'name':"Sword",'damage':5,'value':100}
Shield = {'name':"Shield","endurance":5,'value':100}
#ระบบร้านค้า ชื่อสินค้า คุณสมบัติสินค้าเช่น ดาเมจ และราคา
shop = [Sword , Shield]

#-----------------------------------------------------------------------------------------------------
plystatus = player()
running = True
#loop menu
while running:
	print("MENU")
	try:
		select_mode = int(input("play: 1 shop:2 player_data:3"))
	except:
		print("Only Number")
		continue
	#______________________________________ระบบซื้อของ
	if	select_mode ==2:
			print("Shop want to buy click4")
			print("Back: 0")
			try:
				shop_input = int(input("Number?"))
			except:
				print("WORNG!!!")
				continue
			shop_running = True
			if shop_input == 4:
				#แสดงสินค้า
				while shop_running:
					print("SHOP")
					for item in shop:
						if "damage" in item:
							print(f"{item['name' ]} | damage: {item['damage']} | price: {item['value']}")
						elif "endurance" in item:
							print(f"{item['name']} endurance: {item['endurance']}  | price: {item['value']}")
					print("If you want to but ,just call number ")
					try:
						shop_input_buy = int(input("Number?"))
					except:
						print("WORNG")
						continue
					#ย้อนกลับ
					if shop_input_buy == 0:
						break
					
					#เงื่อนไขการซื้อของรายชิ้น
					if shop_input_buy == 1:
						if plystatus['money'] < Sword['value']:
							print("can't buy")
						elif plystatus['money'] >= Sword['value']:
							print("Comfirm: 2")
							try:
								shop_input_buy_comfirm = int(input("Number: "))
							except:
								print("WRONG!!")
								continue
							if shop_input_buy_comfirm == 2:
								plystatus['money'] -= Sword['value']
								plystatus['attack'] += Sword['damage']
								print("you buy" , Sword)
					
					if shop_input_buy == 2:
						if plystatus['money'] < Shield['value']:
							print("can't buy")
						elif plystatus['money'] >= Shield['value']:
							print("Comfirm: 2")
							try:
								shop_input_buy_comfirm = int(input("Number: "))
							except:
								print("WRONG!!")
								continue
							if shop_input_buy_comfirm == 2:
								plystatus['money'] -= Shield['value']
								plystatus['hp'] += Shield['endurance']
								print("you buy" , Shield)
								
								
							
							
							
							
			if shop_input == 0:
				break
				
	if select_mode == 3:
		print(plystatus)
		
	#จากmenu กด 1 เพื่อเข้าเกม
	if select_mode == 1:
		#เงื่อนไขเข้าเกม
		running_game_loop =True
		while running_game_loop:
			plystatus["hp"] = 100
			print("your opponent")
			mons_rt = monster()
			print("_______________________")
			print("START TURN!!!")
			
			mons_rt["hp"] = 100
			while plystatus["hp"] >0 and mons_rt["hp"] >0:
			
				
				print("Attack Press : 1")
				print("Back: 0 ")
				try:
					attack = int(input("number?"))
				except:
					print("try agian")
					continue
				#ATTACK Hp drop
				if attack == 1:
					mons_rt["hp"] -= plystatus["attack"]
				if mons_rt["hp"] > 1 and attack ==1:
					plystatus["hp"] -= mons_rt["attack"]
				#CRITICAL
				if attack ==1:
					percen = random.randint(1,3)
					if percen == 3:
						mons_rt["hp"] -= plystatus["critical"]
						print("you hit critical damage :", plystatus["critical"])
					print("___________________")
					print("player status:","player HP :",plystatus["hp"],"damage",plystatus["attack"])
					print("monster status","monster HP :",mons_rt["hp"],"monster Damage",mons_rt["attack"])
					print("___________________")
					#check $DRAW win loss
				if plystatus["hp"] <=0 and mons_rt["hp"] <=0:
					print("DRAW")
				elif mons_rt["hp"] <=0:
					print("your win")
					plystatus["score"] += 1
					plystatus["money"] +=10
					print(plystatus)
				elif plystatus["hp"] <=0:
					print("your LOss")
					print(plystatus)
					
				if attack == 0:
					running_game_loop = False
					break
				
			
			#menu when end game
			while plystatus["hp"] <=0 or mons_rt["hp"] <=0:
				try:
					chossen1 = int(input(" 0 to retry and Check player data press2"))
				except:
					print("write agian")
					continue
					
				if chossen1 == 0:
					break
				if chossen1 ==2:
					print(plystatus)
				else:
					chossen1 != 2 or chossen1 != 0
					continue
