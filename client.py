import socket
import threading

tcp_client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
tcp_client_socket.connect(('192.168.43.140',8989))
print("-------------------客户端------------------")
def send_msg(tcp_client_socket):
    while True:
        send=input('>>>')
        tcp_client_socket.send(send.encode("utf-8"))
        print("客户端:"+f'{send}')

def recv_msg(tcp_client_socket):
    while True:
        recv=tcp_client_socket.recv(1024).decode("utf-8")
        if recv:
            print("服务器："+f"{recv}")
        else:
            print("服务器wa了")
            break
    tcp_client_socket.close()
threading.Thread(target=send_msg,args=(tcp_client_socket,)).start()
threading.Thread(target=recv_msg,args=(tcp_client_socket,)).start()
