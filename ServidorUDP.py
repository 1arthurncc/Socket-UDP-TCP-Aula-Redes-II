import socket

#criando o socket 
socketUDP = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
socketUDP.bind(("127.0.0.1", 2023))
print("Servidor UDP esta esperando mensagem!")

parMsgEndereco = socketUDP.recvfrom(1024)

msg = parMsgEndereco[0]
endereco = parMsgEndereco[1]
msgCliente = "Mensgame do cliente:{}".format(msg)
ipCliente = "Endereco IP do cliente:{}".format(endereco)
print(msgCliente)
print(ipCliente)

socketUDP.sendto(str.encode("Essa e uma msg para o cliente!"), endereco)