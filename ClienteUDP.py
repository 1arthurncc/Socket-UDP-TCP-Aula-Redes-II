import socket

socketUDP = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

socketUDP.sendto(str.encode("AIU zeca broxa"), ("150.162.150.130", 2006))

resposta = socketUDP.recvfrom(1024)

msg = "mensagem do sevidor: {}".format(resposta[0])
print(msg)