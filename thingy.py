import sys, json,datetime 


def add():
    if 'uArg' not in globals() or len(uArg.strip())==0:
        raise Exception("No description given")
    
    data = None
    with open('tasks.json', 'r') as f:
        data = json.load(f)
    highest = 0
    if len(data)!= 0:
        for key in data.keys():
            if int(key)>highest:
                highest = int(key)
        highest+=1
    newTask = {str(highest):{
               "description":uArg,
               "status":"todo",
               "createdAt":datetime.datetime.now().isoformat(timespec='seconds'),
               "updatedAt":"N/A"}}
    data.update(newTask)
    
    with open('tasks.json', 'w') as f:
        json.dump(data, f, indent = 4)

def update():
    if 'uArg2' not in globals() or len(uArg2.strip())==0:
        raise Exception("No valid arguments given")
    
    
    with open('tasks.json', 'r') as f:
        data = json.load(f)
    try:
        data[uArg]
    except Exception as e:
        print("No valid task given")
        return
    data[uArg]["description"]=uArg2
    data[uArg]["updatedAt"]=datetime.datetime.now().isoformat(timespec='seconds')
    
    with open('tasks.json', 'w') as f:
        json.dump(data, f, indent = 4)

def mark():
    if 'uArg' not in globals():
        raise Exception("No valid argument given")
    with open('tasks.json', 'r') as f:
        data = json.load(f)
    try:
        data[uArg]
    except Exception as e:
        print("No valid task given")
        return
        
    if len(sys.argv[1]) == 9:
        data[uArg]['status']='done'
    else:
        data[uArg]['status']='in-progress'
    data[uArg]["updatedAt"]=datetime.datetime.now().isoformat(timespec='seconds')
    with open('tasks.json', 'w') as f:
        json.dump(data, f, indent = 4)


def list():
    with open('tasks.json', 'r') as f:
                data = json.load(f)
    if 'uArg' in globals():
        if uArg != "done" and uArg != "todo" and uArg != "in-progress":
            raise Exception("Invalid status")
        
        newData={}
        for key in data.keys():
            if data[key]['status']==uArg:
                newData[key]=data[key]
        print(newData)
    else:
        print(data)
        

def delete():
    if 'uArg' not in globals():
        raise Exception("No task given")
    
    with open('tasks.json', 'r') as f:
        data = json.load(f)
    try:
        data[uArg]
    except Exception as e:
        print("No valid task given")
        return
    data.pop(uArg)
    
    
    with open('tasks.json', 'w') as f:
        json.dump(data, f, indent = 4)

commands = {
    "add":add,
    "update":update,
    "delete":delete,
    "mark-in-progress":mark,
    "mark-done":mark,
    "list":list
}
try:
    if len(sys.argv) > 2:
        uArg = sys.argv[2]
        if len(sys.argv)>3:
            uArg2 = sys.argv[3]
    commands[sys.argv[1]]()
except (KeyError, IndexError):
    print("Invalid command")
except Exception as e:
    print(e)
