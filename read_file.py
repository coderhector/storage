import sys, subprocess

# limpia la terminal:
subprocess.call(["cmd.exe","/C","cls"])

# ingresa nombre del documento buscado:
filename = input( "\n\tFile search... ('x', to finish) : " )
if filename == "x":
    sys.exit()

# ruta en nuestro ordenador donde se busca el documento:
client_route = "C:\\Users\\coder\\OneDrive\\Escritorio\\projects_github\\storage\\clients"+"\\"+filename+".txt"

# lee el documento que esta en el archivo "clients":
with open(client_route,"r") as file:
    mess = file.readlines()
    
    # aqui limpio el caracter '\n':
    clean = []
    for i in mess:
        clean.append(i[:-1])

    # almacenado como tupla:
    stock = []
    stock.append((clean[0], tuple(clean[1:])))

    # convertir a diccionario:
    response = dict(stock)

    print(response)


