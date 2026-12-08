bits = 9
for num in range(1<<bits):
	print(" ".join(f"{num:0{bits}b}"))
	if(f"{num:0{bits}b}" == "000000111"):
		print("HEY ALLL")
		break
