# __project__: "storage"
# __description__: ""
# __author__: "Héctor Rodríguez"
# __email__: "coderhector@gmail.com"
# __version__: "0.0.1"
# __date__: "2017/09/08"
# __software__: "Python"
# __site__: "Hecho en México"

import sys, subprocess
from io import open

flag = False

while not flag:

	# limpia la terminal:
	subprocess.call(["cmd.exe", "/C", "cls"])
	try:
		# asignar nombre del documento:
		filename = input( "\tFilename ('x', to finish) : " )
		if filename == "x":
			sys.exit()

		# ruta en nuestro ordenador donde pretendemos colocar el documento:
		client_route = "C:\\Users\\coder\\OneDrive\\Escritorio\\projects_github\\storage\\clients\\"+filename+".txt"

		# nombre del campo:
		field = input("Field name : ")

		# se crea el documento en la ruta de nuestro ordenador:
		with open(client_route,"a") as file:
			file.write( field+"\n" )

		# cantidad de registos que deseamos asignar:
		records = int(input("How many records : "))
		# colocamos nuestros registros segun la cantidad que asignamos:
		for i in range(records):
			# se guardan en el documento asignado:
			with open(client_route,"a") as file:
				# nombre del registro:
				record = input("Record name : ")
				file.write(record+"\n")
				flag = True

	# evalua dato no procesable:
	except ValueError:
		print("Don't get it correct data, try again!\n.....To finish type 'x'")