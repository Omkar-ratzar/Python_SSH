#Making a python script on my own to connect to orchestrate commands through SSH..
#take inputs for ssh IP, usernames, passwords.
import paramiko


print("Enter your SSH details for each node you need to connect to.")
SSH_IP_ADDRESSES=[]
SSH_USERNAMES=[]
SSH_PASSWORDS=[]
SSH_PORTS=[]
while(True):
    SSH_IP_ADDRESSES.append(input("Enter your IP address ").strip())
    SSH_PORTS.append(input("Enter your port, press enter to use default port (DEFAULT PORT IS 22) ").strip() or "22")

    SSH_USERNAMES.append(input("Enter your Username for corresponding IP address ").strip())
    SSH_PASSWORDS.append(input("Enter your Password for above ").strip())

    breaker=input("Do you want to add another one? [Y,N] ".strip())

    if(breaker=='N' or breaker=='n'):
        print("[+] Enter the command you need to run on these nodes")
        break
    else:
        print("[+] Adding another connection as requested")
        pass

cmd=input()

# i=0 #iterator that we will use later on
for i in range(len(SSH_USERNAMES)):
    ssh_client=paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_client.connect(hostname=SSH_IP_ADDRESSES[i],port=SSH_PORTS[i],username=SSH_USERNAMES[i],password=SSH_PASSWORDS[i])


    stdin, stdout, stderr = ssh_client.exec_command(cmd)
    out = stdout.read().decode(errors='ignore')
    err = stderr.read().decode(errors='ignore')

    out = out.replace('\r\n', '\n')
    err = err.replace('\r\n', '\n')

    if out.strip():
        print(f"[OUTPUT] {SSH_USERNAMES[i]}@{SSH_IP_ADDRESSES[i]}:\n{out}")
    else:
        print(f"[OUTPUT] {SSH_USERNAMES[i]}@{SSH_IP_ADDRESSES[i]}: <no output>")

    if err.strip():
        print(f"[ERROR] {SSH_USERNAMES[i]}@{SSH_IP_ADDRESSES[i]}:\n{err}")
    ssh_client.close()
