import sqlite3
from bottle import route, get, post, run, debug, template, request, static_file, error, redirect, response
secret_key = "2borknot2bthatisthequesiton"

#################################################################################################################################################################
# custom sqlite - bottle functions
def readallcontents(account, table_name):
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""SELECT task, Time, Description, id FROM '{table_name}' WHERE status LIKE '1'""")
    result = c.fetchall()
    c.close()
    return result

def readAllIds(account, table_name):
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""SELECT id FROM '{table_name}' WHERE status LIKE '1'""")
    result = c.fetchall()
    c.close()
    return result

def checkaccounts():
    conn = sqlite3.connect('accounts.db')
    c = conn.cursor()
    c.execute("SELECT username, password, List1, List2, List3, List4, List5, Tablename1, Tablename2, Tablename3, Tablename4, Tablename5 FROM accounts")
    result = c.fetchall()
    c.close()
    return result

def accountdetails(accounts,number):
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            table_name = account[1+number]
            username = account[0]
    return username, table_name

def updaterow(account,table_name, task, time, description,id_number):
    print(account, table_name)
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""UPDATE '{table_name}' SET task = ?, status = ?, time = ?, description = ? WHERE id LIKE ?""", (task, "1", time, description, id_number))
    conn.commit()
    c.close()

def removerow(account,table_name, value, id_number):
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""UPDATE '{table_name}' SET status = ? WHERE id LIKE ?""", (value, id_number))
    conn.commit()
    c.close()

def addrow(account, table_name, task, time, description):
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""INSERT INTO '{table_name}' (task, status, time, description) VALUES (?,?,?,?)""", (task, "1", time, description))
    conn.commit()
    c.close()

def updatetitle(number, edited_title, username):
    print(number)
    table_position = f"Tablename{number}"
    conn = sqlite3.connect('accounts.db')
    c = conn.cursor()
    c.execute(f"""UPDATE 'accounts' SET '{table_position}' = ? WHERE username LIKE ?""", (edited_title, username))
    conn.commit()
    c.close()

#######################################################################################################################################################################

#main page
@get("/")
def get_homepage():
    #logs out the user
    if request.forms.get("log_out"):
        print("hello")
        accounts = checkaccounts()
        for account in accounts:
            if request.get_cookie(f"{account[0]}",secret=secret_key):
                print(account[0])
                response.delete_cookie(f"{account[0]}",secret=secret_key)
                output = template("home_page.tpl",)
                return output
    #verifying cookie users
    accounts = checkaccounts()
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            username = account[0]
            table_names = [account[7],account[8],account[9],account[10],account[11]]
            output = template("logged_in.tpl",account=username,table_names=table_names)
            return output
        else:
            pass
    output = template("home_page.tpl",)
    return output

@post('/')
def post_homepage():
    #logs out the user
    if request.forms.get("log_out"):
       redirect('/logout')
    #logs in the user
    if request.forms.get("log_in"):
        username = request.forms.get("username")
        password = request.forms.get("password")
        conn = sqlite3.connect('accounts.db')
        accounts = checkaccounts()
        for account in accounts:
            if account[0] == username and account[1] == password:
                response.set_cookie(f"{username}", username, secret=secret_key)
                print("user entered: {} and {} succeded when compared to {} and {}".format(username,password,account[0],account[1]))
                break
            else:
                print("user entered: {} and {} failed when compared to {} and {}".format(username,password,account[0],account[1]))
                pass            
    accounts = checkaccounts()
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            username = account[0]
            table_names = [account[7],account[8],account[9],account[10],account[11]]
            output = template("logged_in.tpl",account=username,table_names=table_names)
            return output
        else:
            pass
    redirect('/')

##########################################################################################################################################################

@get('/table<no:int>')
def get_table(no):
    print(no)
    accounts = checkaccounts()
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            table_name = account[1+no]
            username = account[0]
            result = readallcontents(username, table_name)
            ids = readAllIds(username, table_name)
            table_names = [account[7],account[8],account[9],account[10],account[11]]
            output = template("table.tpl",ids=ids,rows=result,account=username,table_name=account[no+6],no=no,table_names=table_names)
            return output
        else:
            redirect(f'/table/{no}')
            
            

@post('/table<no:int>')
def post_table(no):
    print(no)
    accounts = checkaccounts()
    username, table_name = accountdetails(accounts, no)
    ids = readAllIds(username, table_name)

    #logs out the user
    if request.forms.get("log_out"):
        redirect('/logout')

    #update table title
    if request.POST.get("update_title"):
        edited_title = request.POST.get("edited_title")
        if edited_title == "":
            pass
        else:
            updatetitle(no, edited_title, username)

    #checks to update rows within a table
    for id in ids:
        id_number = str(id)[1:-2]
        print(id_number)
        if request.forms.get(f"submit:{id_number}"):
            print(id_number, "was chosen")
            task = request.forms.get(f"edited_task:{id_number}")
            time = request.forms.get(f"edited_time:{id_number}")
            description = request.forms.get(f"edited_description:{id_number}")
            print(task,time,description)
            if task == "" or time == "" or description == "":
                pass
            else:
                updaterow(username,table_name,task,time,description,id_number)    
        else:
            print(id_number, "it failed")


    #checks to remove rows from a table
    if request.POST.get("finalise"):
        for id in ids:
            id_number = str(id)[1:-2]
            print(id_number)  
            print(f"optionbox:{id_number}")
            value = request.POST.get(f"optionbox:{id_number}")
            print(value)
            if request.POST.get(f"optionbox:{id_number}") == "0":
                removerow(username, table_name, value, id_number)
            else:
                pass


    #checks to add a new row to the table
    if request.POST.get("add_button"):
        #collect parameters
        task = request.forms.get("new_task").strip()
        time = request.forms.get("new_time").strip()
        description = request.forms.get("new_description").strip()
        print("printing tasks:", task,time,description)
        #checks if all parameters (contents) are filled
        if task == "" or time == "" or description == "":
            pass
        else:
            addrow(username, table_name, task, time, description)
    else:
        redirect(f'/table{no}')
    redirect(f'/table{no}')

###############################################################################################################################################################
#additional pages / error control / managment
@route('/logout')
def logout():
    accounts = checkaccounts()
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            response.delete_cookie(f"{account[0]}",secret=secret_key)
        redirect('/')

@route('/help')
def test():
    return template("help.html")

#Call static folder contents
@route('/static/<filepath:path>')
def load_static(filepath):
    return static_file(filepath, root='./static')


@error(403)
def mistake403(code):
    return 'There is a mistake in your url!'


@error(404)
def mistake404(code):
    return 'Sorry, this page does not exist!'


debug(True)
run(host="0.0.0.0", reloader=True)
# remember to remove reloader=True and debug(True) when you move your
# application from development to a productive environment