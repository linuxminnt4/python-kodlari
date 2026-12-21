sicak = int(input("sıcaklık ölçüsünü girin:"))
if sicak<=0:
	print("çok soğuk")
elif sicak<=10:
	print("soğuk")
elif sicak<=20:
	print("ılık")
elif sicak<=28:
	print("sıcak")
else:
	print("çok sıcak")
