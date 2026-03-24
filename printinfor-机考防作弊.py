import os
import uuid
import time
def print_infor():

    addr = hex(uuid.getnode())[2:].upper()

    #mac address

    mac= '-'.join(addr[i:i+2] for i in range(0, len(addr), 2))

    #computer name

    name = os.popen("hostname").read()
    #current path
    cwd=os.getcwd()
    #time
    t=time.localtime()
    time_str2=f"{t.tm_year}年{t.tm_mon}月{t.tm_mday}日 {t.tm_hour}:{t.tm_min}:{t.tm_sec}"
    print(f"计算机名：{name} Mac地址:{mac} \n当前路径：{cwd}\n现在时间：{time_str2} ")
if __name__ == '__main__':
    print_infor()
    