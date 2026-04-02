from os import listdir,system,chdir
from subprocess import run
print("Loading dates......")
datefile=open(__file__.replace('main.py','gregorian.txt'),'r',-1,encoding='utf-8')
dates=eval(datefile.read())
cyclesize=len(dates)
datefile.close()
daysofweek=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
system("C:")
system('cls')
ridlist=[]
lsid=[]
sid=""
rid=0
bins=listdir("C:\\$Recycle.Bin")
from os import listdir
#print(bins)
for i in bins:
    if len(i)>8:
        lsid=i.split('-')
        lsid=lsid[:-1]
        ridlist.append(int(i.split('-')[-1]))
for i in lsid:
    sid+=i+"-"
sortedridlist=ridlist.copy()
sortedridlist.sort()
sid=sid[:-1]
output=str(run(["whoami.exe","/user"],capture_output=True).stdout)
rid=int(str(output.split("\n")[-1])[2:].replace("\\r",'\r').replace("\\n","\n").split('\n')[-2].split('-')[-1])
chdir(f"C:\\$Recycle.Bin\\{sid}-{rid}")
print("RecycleBinView 1.0 (type help for a list of commands)")
command=""
while True:
    command=input()
    if command=='help':
        print("Manual for RecycleBinView 1.0:")
        print("help: outputs manuals")
        print("swusr: switches the user's bin to another user. Inputted via rid. Supported only if ran via admin.")
        print("Example: swusr 1001")
        print("listrid: lists all rid's. No parameters.")
        print("dir: lists files in $I or $R (or desktop.ini)")
        print("clean: empties the current bin, clean /all empties all the contents including desktop.ini. clean /terminal cleans the terminal")
        print("rawtotimestamp: the same timestamp conversion algorithm as readmeta, but you have to type in a number that represents the timestamp")
        print("readmeta [file]: reads the metadata of this file. Example: readmeta $IA1B2C3")
    elif command[:5]=='swusr':
        if rid in ridlist:
            try:
                rid=int(command[6:])
                chdir(f"C:\\$Recycle.Bin\\{sid}-{rid}")
                print("Success")
            except OSError as e:
                print(f"An operating system error has happened {e}")
        else:
            print(f"Error: RID of {command[6:]} not found. Check using the command listrid.")
    elif command[:7]=='listrid':
        if len(command)==7:
            for i in ridlist:
                print(i)
        elif command[8:]=='/sort':
            for i in sortedridlist:
                print(i)
        else:
            print("The arguments of this command are invalid")
    elif command=="dir":
        if len(listdir(f"C:\\$Recycle.Bin\\{sid}-{rid}"))>0:
            for i in listdir(f"C:\\$Recycle.Bin\\{sid}-{rid}"):
                print(i)
        else:
            print("This bin is empty")
    elif command[:8]=="readmeta":
        if command[9:11]=="$I":
            file=open(f"C:\\$Recycle.Bin\\{sid}-{rid}\\{command[9:]}",encoding='latin-1')
            data=file.read()
            filesize=data[8:16][::-1]
            filesize_decimal=0
            timestamp_raw=data[16:24][::-1]
            timestamp_dec=0
            for i in range(len(filesize)):
                filesize_decimal+=ord(filesize[i])*(2**(56-i*8))
            for i in range(len(timestamp_raw)):
                timestamp_dec+=ord(timestamp_raw[i])*(2**(56-i*8))
            if timestamp_dec<0:
                timestamp_dec*=-1
            if timestamp_dec>=2**63:
                timestamp_dec-=2**64
            daysfromepoch=int(timestamp_dec//10000000//86400)
            path_bytes=data[24:]
            path_utf16=""
            weekday=daysfromepoch%7
            weekday=daysofweek[weekday]
            time=int(timestamp_dec)%864000000000
            subsecs=str(int(time%10000000))
            subsecs="0"*(7-len(subsecs))+subsecs
            hours=str(int(time//10000000//3600))
            hours="0"*(2-len(hours))+hours
            mins=str(int(time//10000000%3600//60))
            mins="0"*(2-len(mins))+mins
            secs=str(int(time//10000000%60))
            secs="0"*(2-len(secs))+secs
            for i in range(int(len(path_bytes)/2)):
                path_utf16+=chr(ord(path_bytes[i*2+1])*256+ord(path_bytes[i*2]))
            file.close()
            print(f"Original path: {path_utf16[1:]}")
            print(f"File size: {filesize_decimal} bytes")
            date=list(dates[daysfromepoch%cyclesize])
            date[0]+=daysfromepoch//cyclesize*400+1600
            date[1]=months[date[1]-1]
            #if timestamp_dec>=2**63:
                #timestamp_dec-=2**64
            print(f"Raw timestamp: {timestamp_dec}")
            if timestamp_dec>=0:
                print(f"Timestamp: {weekday} {date[2]} {date[1]} {date[0]} {hours}:{mins}:{secs}.{subsecs}")
            else:
                print(f"Timestamp (Warning: dates before 1582 may break the gregorian calendar logic): {weekday} {date[2]} {date[1]} {date[0]} {hours}:{mins}:{secs}.{subsecs}")
        else:
            print("The file to read is invalid")
    elif command=="rawtotimestamp":
        timestamp_dec=int(input("Enter the timestamp in the decimal format: "))
        if timestamp_dec<0:
            timestamp_dec*=-1
        if timestamp_dec>=2**63:
            timestamp_dec-=2**64
        daysfromepoch=int(timestamp_dec//10000000//86400)
        weekday=daysfromepoch%7
        weekday=daysofweek[weekday]
        time=int(timestamp_dec)%864000000000
        subsecs=str(int(time%10000000))
        subsecs="0"*(7-len(subsecs))+subsecs
        hours=str(int(time//10000000//3600))
        hours="0"*(2-len(hours))+hours
        mins=str(int(time//10000000%3600//60))
        mins="0"*(2-len(mins))+mins
        secs=str(int(time//10000000%60))
        secs="0"*(2-len(secs))+secs
        date=list(dates[daysfromepoch%cyclesize])
        date[0]+=daysfromepoch//cyclesize*400+1600
        date[1]=months[date[1]-1]
        #if timestamp_dec>=2**63:
            #timestamp_dec-=2**64
        print(f"Raw timestamp: {timestamp_dec}")
        if timestamp_dec>=0:
            print(f"Timestamp: {weekday} {date[2]} {date[1]} {date[0]} {hours}:{mins}:{secs}.{subsecs}")
        else:
            print(f"Timestamp (Warning: dates before 1582 may break the gregorian calendar logic): {weekday} {date[2]} {date[1]} {date[0]} {hours}:{mins}:{secs}.{subsecs}")
    elif command[:5]=="clean":
        confirm="y"
        if command[6:]!="/terminal":
            confirm=input("Are you sure you want to empty this bin? (doesn't include directories) (y if yes) ")
        if confirm=="y":
            if command[6:]=="/all":
                system(f"del /f /q /a C:\\$recycle.bin\\{sid}-{rid}\\*")
            elif command[6:]=="/terminal":
                system('cls')
            elif command[5:]=="":
                system(f"del /f /q /a C:\\$recycle.bin\\{sid}-{rid}\\$*")
            else:
                print("The arguments of this command are invalid")
                
    else:
        print('This command is not found. Check for typos in this command. Type "help" for a list of commands.')