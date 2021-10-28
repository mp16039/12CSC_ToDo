#bottle library
from re import I
import sqlite3
from bottle import route, get, post, run, debug, template, request, static_file, error, redirect, response
secret_key = "secretkeywouldbeinsertedhere"
#email library
import smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
#random library
import random

#################################################################################################################################################################
# custom sqlite - bottle functions
#################################################################################################################################################################
#Account functions

#Extracts data from accounts.db 
def checkaccounts():
    conn = sqlite3.connect('accounts.db')
    c = conn.cursor()
    c.execute("SELECT username, password, List1, List2, List3, List4, List5, Tablename1, Tablename2, Tablename3, Tablename4, Tablename5, email, Id FROM accounts")
    result = c.fetchall()
    c.close()
    return result

#Obtains requested table via accounts.db and dyanmic route number
def accountdetails(accounts,number):
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            table_name = account[1+number]
            username = account[0]
    return username, table_name

################################################################################################################################################################
#Table functions

#reads all content from user.db > one table
def readallcontents(account, table_name):
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""SELECT task, Time, Description, id FROM '{table_name}' WHERE status LIKE '1'""")
    result = c.fetchall()
    c.close()
    return result

#reads all ids from table
def readAllIds(account, table_name):
    conn = sqlite3.connect(f'{account}.db')
    c = conn.cursor()
    c.execute(f"""SELECT id FROM '{table_name}' WHERE status LIKE '1'""")
    result = c.fetchall()
    c.close()
    return result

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

######################################################################################################################################################################
#Account functions

def updatetitle(number, edited_title, username,):
    print(number)
    table_position = f"Tablename{number}"
    conn = sqlite3.connect('accounts.db')
    c = conn.cursor()
    c.execute(f"""UPDATE 'accounts' SET '{table_position}' = ? WHERE username LIKE ?""", (edited_title, username))
    conn.commit()
    c.close()

def migrateAccount(name,password,email,id,code):
    conn = sqlite3.connect('temporary_storage.db')
    c = conn.cursor()
    c.execute(f"""DELETE FROM 'Temporary' WHERE name LIKE ? AND password LIKE ?""", (name,password))
    conn.commit()
    c.close()
    tables = []
    conn = sqlite3.connect(f'{name}.db') 
    for i in range(1,6):  
        table = str('0' * (5-len(str((id-1)*5+i)))) + str((id-1)*5+i)
        print(table)
        conn.execute(f"CREATE TABLE'{table}' (id INTEGER PRIMARY KEY, task char(100) NOT NULL,status bool NOT NULL ,time NUMERIC NOT NULL, description TEXT NOT NULL)")
        tables.append(table)
    conn.commit()
    conn = sqlite3.connect('accounts.db')
    c = conn.cursor()
    c.execute(f"""INSERT INTO 'accounts' (Id, Username, Password, List1, List2, List3, List4, List5, Tablename1, Tablename2, Tablename3, Tablename4, Tablename5, email) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (id,name, password, tables[0], tables[1], tables[2], tables[3], tables[4], 'New Table', 'New Table', 'New Table', 'New Table', 'New Table', email))
    conn.commit()
    c.close()

def updateAccount(name,password,email):
    conn = sqlite3.connect('temporary_storage.db')
    c = conn.cursor()
    c.execute(f"""DELETE FROM 'Temporary' WHERE name LIKE ? AND email LIKE ?""", (name,email))
    conn.commit()
    c.close()
    conn = sqlite3.connect('accounts.db')
    c = conn.cursor()
    c.execute(f"""UPDATE 'accounts' SET 'password' = ? WHERE username LIKE ? AND email LIKE ?""", (password, name, email))
    conn.commit()
    c.close()
    

    
#######################################################################################################################################################################
#Temporary functions

def addTemporary(code,account_name,password,email,method):
    conn = sqlite3.connect(f'temporary_storage.db')
    c = conn.cursor()
    c.execute(f"""INSERT INTO 'Temporary' (code, name, password, email,method) VALUES (?,?,?,?,?)""", (code, account_name, password, email,method))
    conn.commit()
    c.close()

def readTemporary():
    conn = sqlite3.connect('temporary_storage.db')
    c = conn.cursor()
    c.execute("SELECT code, name, password, email, method FROM Temporary")
    result = c.fetchall()
    c.close()
    return result

############################################################################################################################################################
#Email functions

#email bot
def emailsystem(receiver_email,text,html):
    sender_email = "" #email account would be inserted here
    password = "" #email password would be inserted here

    message = MIMEMultipart("alternative")
    message["Subject"] = "ToDo Turtle email service"
    message["From"] = sender_email
    message["To"] = receiver_email

    # Turn these into plain/html MIMEText objects
    part1 = MIMEText(text, "plain")
    part2 = MIMEText(html, "html")

    # Add HTML/plain-text parts to MIMEMultipart message
    # The email client will try to render the last part first
    message.attach(part1)
    message.attach(part2)

    # Create secure connection with server and send email
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message.as_string())

#generate code
def generateCode():
    code = "0"
    for i in range(9):
        code = code + str(random.randint(1,9))
    return code

#formatted email: sign up 
def email_signup(account_name,code):
    text = f"""\
    Hi, {account_name}
    Welcome to ToDo Turtle.
    Activate your account and log in.
    Click here:
    http://127.0.0.1:8080/{code}/authenticate"""
    html = f"""\
    <html>
    <body>
        <p>Hi, {account_name}<br>
            Welcome to ToDo Turtle.<br>
            Activate your account and log in. <br>
            <a href="http://127.0.0.1:8080/{code}/authenticate">Click me!</a> 
            <br>
            <img src="https://i.ibb.co/s9rkZNt/To-Do-Turtle.png" border="1px" style="height:100px;width:100px">
        </p>
    </body>
    </html>
    """
    return text,html

#formatted email: recover password
def email_recover(account_name,code):
    text = f"""\
    Hi, {account_name}
    Lost your password?
    Click here:
    http://127.0.0.1:8080/{code}/recover"""
    html = f"""\
    <html>
    <body>
        <p>Hi, {account_name}<br>
            Lost your password?<br>
            Click here:<br>
            <a href="http://127.0.0.1:8080/{code}/recover">Click me!</a> 
            <br>
            <img src="https://i.ibb.co/s9rkZNt/To-Do-Turtle.png" border="1px" style="height:100px;width:100px">
        </p>
        </p>
    </body>
    </html>
    """
    return text,html


#######################################################################################################################################################################
#main page routes
#main page
@get("/")
def get_homepage():
    email_error = False
    incorrect = False
    username_error = False
    password_error = False
    field_error = False
    recover_error = False
    account_name = ""
    password = ""
    confirmed_password = ""
    email = ""
    username= ""
    #logs out the user
    if request.forms.get("log_out"):
        print("hello")
        accounts = checkaccounts()
        for account in accounts:
            if request.get_cookie(f"{account[0]}",secret=secret_key):
                print(account[0])
                response.delete_cookie(f"{account[0]}",secret=secret_key)
                output = template("home_page.tpl", password_error = password_error, username_error = username_error, email_error=email_error, field_error=field_error, password2=password,password3=confirmed_password,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=password,recover_error=recover_error)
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
    output = template("home_page.tpl",username_error=username_error, email_error=email_error, password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=password,recover_error=recover_error)
    return output


@post('/')
def post_homepage():
    i=0
    email_error = False
    recover_error = False
    incorrect = False
    username_error = False
    password_error = False
    field_error = False
    passcode=""
    email=""
    username = ""
    account_name = ""
    password = ""
    confirmed_password = ""
    #logs out the user
    if request.forms.get("log_out"):
       redirect('/logout')

    #logs in the user
    if request.forms.get("log_in"):
        username = request.forms.get("username")
        passcode = request.forms.get("password1")
        accounts = checkaccounts()
        if len(username) < 1 or len(passcode) < 1:
            output = template("home_page.tpl",username_error=username_error, email_error=email_error, password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,recover_error=recover_error)
            return output
        for account in accounts:
            if account[0] == username and account[1] == passcode:
                response.set_cookie(f"{username}", username, secret=secret_key)
                print("user entered: {} and {} succeded when compared to {} and {}".format(username,passcode,account[0],account[1]))
                break
            if account[0] != username and account[1] == passcode:
                i += 1
                print("error:1")
            if account[0] == username and account[1] != passcode:
                i += 1
                print("error:2")
            if account[0] != username and account[1] != passcode:
                i += 1
                print("error:3")
            else:
                print("user entered: {} and {} failed when compared to {} and {}".format(username,passcode,account[0],account[1]))
                pass
        if  i == len(accounts):
            incorrect = "True"
            output = template("home_page.tpl",username_error=username_error, email_error=email_error, password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,recover_error=recover_error)
            return output

    #establish user content via cookies       
    accounts = checkaccounts()
    for account in accounts:
        if request.get_cookie(f"{account[0]}",secret=secret_key):
            username = account[0]
            table_names = [account[7],account[8],account[9],account[10],account[11]]
            output = template("logged_in.tpl",account=username,table_names=table_names)
            return output
    
    #recover password
    if request.POST.get("recover"):
        username = request.forms.get("username")
        passcode = request.forms.get("password1")
        temporary = readTemporary()
        if len(temporary) > 0:
            for content in temporary:
                if username == content[1] and content[4] == "recover":
                    recover_error = "True"
                    output = template("home_page.tpl",username_error=username_error, email_error=email_error, password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,recover_error=recover_error)
                    return output      
        accounts = checkaccounts()
        account_name = request.forms.get("username")
        for account in accounts:
            if account_name == account[0]:
                print("this works")
                method = "recover"
                while True:
                    code = generateCode()
                    contents = readTemporary()
                    for content in contents:
                        if code == content[0]:
                            code == "Not unique"
                            print(code)
                    if code != "Not unique":
                        break  
                email=account[12]
                text,html = email_recover(account_name,code)
                emailsystem(email,text,html)
                addTemporary(code,account_name,password,email,method)   
              
    #sign up form
    if request.forms.get("sign_up"):
        account_name = str(request.forms.get("account_name"))
        password = request.forms.get("password2")
        confirmed_password = request.forms.get("password3")
        email = request.forms.get("email")
        accounts = checkaccounts()
        temporary = readTemporary()
        if len(password) <= 0 or len(confirmed_password) <= 0 or len(account_name) <= 0 or len(email) <= 0:
            field_error = "True"
            print("field error has occured")
        for account in accounts:
            if account_name == account[0]:
                username_error = "True"
                print("username error has occured")
                print(account_name)
        if password != confirmed_password:
            password_error = "True"
            print("password error has occured")
        if password_error == "True" or username_error == "True" or field_error == "True" or email_error == "True":
            output = template("home_page.tpl", password_error = password_error, username_error = username_error, email_error=email_error, field_error = field_error,password2=password,password3=confirmed_password,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,recover_error=recover_error)
            return output
        else:
            method="authenticate"
            while True:
                code = generateCode()
                contents = readTemporary()
                for content in contents:
                    if code == content[0]:
                        code == "Not unique"
                        print(code)
                if code != "Not unique":
                    break  
            text,html = email_signup(account_name,code)
            emailsystem(email,text,html)
            addTemporary(code,account_name,password,email,method)    
    redirect('/')

##########################################################################################################################################################
#email link routes

@get('/<code:int>/authenticate')
def confirm_acount(code):
    link = False
    id = ""
    i = 1
    contents = readTemporary()
    for content in contents:
        if code == content[0]:
            link = True
    if link != True:
        redirect('/')
    else:
        method = "authenticate"
        contents = readTemporary()
        for content in contents:
            if code == content[0] and method == content[4]:
                name = content[1]
                password = content[2]
                email = content[3]
        accounts = checkaccounts()
        while True: 
            for account in accounts:
                if i != int(account[13]):
                    break
                else: 
                    i += 1
            id = i
            break 
        print(id)           
        migrateAccount(name,password,email,id,code)
        redirect('/')

@get('/<code:int>/recover')
def confirm_acount(code):
    incorrect = False
    username_error = False
    password_error = False
    field_error = False
    account_name = ""
    password = ""
    passcode = ""
    confirmed_password = ""
    email = ""
    username= ""
    link = "False"
    contents = readTemporary()
    for content in contents:
        if code == content[0]:
            link = "True"
    output= template('recover.tpl',username_error=username_error,password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,code=code,link=link)
    return output

@post('/<code:int>/recover')
def post_confirm(code):
    recover_error=False
    incorrect = False
    username_error = False
    password_error = False
    field_error = False
    account_name = ""
    password = ""
    passcode = ""
    confirmed_password = ""
    email = ""
    username= ""
    link ="True"
    if request.forms.get('change'):
        password = request.forms.get("password2")
        confirmed_password = request.forms.get("password3")
        if password != confirmed_password:
            password_error = "True"
            output= template('recover.tpl',username_error=username_error,password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,code=code,link=link,recover_error=recover_error)
            return output
        if len(password) <= 0 or len(confirmed_password) <= 0:
            field_error = "True"
            output= template('recover.tpl',username_error=username_error,password_error=password_error,password2=password,password3=confirmed_password,field_error=field_error,account_name=account_name,email=email,incorrect=incorrect,username=username,passcode=passcode,code=code,link=link,recover_error=recover_error)
            return output
        method = "recover"
        contents = readTemporary()
        for content in contents:
            if code == content[0] and method == content[4]:
                name = content[1]
                email = content[3]
                updateAccount(name,password,email)
    redirect('/')

##########################################################################################################################################################
#table route

@get('/table<no:int>')
def get_table(no):
    #establish user content via cookies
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
    redirect(f'/table{no}')
            
            

@post('/table<no:int>')
def post_table(no):
    #establish user content via cookies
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