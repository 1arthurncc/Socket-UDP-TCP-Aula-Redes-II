import socket

socketUDP = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

socketUDP.sendto(str.encode("AIU zeca broxa"), ("127.0.0.1", 2023))

resposta = socketUDP.recvfrom(1024)

msg = "mensagem do sevidor: {}".format(resposta[0])
print(msg)