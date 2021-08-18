import sqlite3
from bottle import route, get, post, run, debug, template, request, view, static_file, error, redirect

# only needed when you run Bottle on mod_wsgi
from bottle import default_app
  
def readallcontents():
    conn = sqlite3.connect('todo.db')
    c = conn.cursor()
    c.execute("SELECT task, Time, Description, id FROM todo WHERE status LIKE '1'")
    result = c.fetchall()
    c.close()
    return result

def readAllIds():
    conn = sqlite3.connect('todo.db')
    c = conn.cursor()
    c.execute("SELECT id FROM todo WHERE status LIKE '1'")
    result = c.fetchall()
    c.close()
    return result

@get("/")
def get_homepage():
    result = readallcontents()
    ids = readAllIds()
    output = template("home_page.tpl", rows=result, ids=ids)
    return output

@post('/')
def post_homepage():
    ids = readAllIds()
    print(ids)
    #checks to update rows within a table
    for id in ids:
        id_number = str(id)[1]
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
                conn = sqlite3.connect('todo.db')
                c = conn.cursor()
                c.execute("UPDATE todo SET task = ?, status = ?, time = ?, description = ? WHERE id LIKE ?", (task, "1", time, description, id_number))
                conn.commit()
        else:
            print(id_number, "it failed")
    #checks to remove rows from a table
    if request.forms.get("finalise"):
        for id in ids:
            id_number = str(id)[1]
            print(id_number)   
            print(request.forms.get(f"status:{id_number}"))
            if request.forms.get(f"status:{id_number}") == "closed":
                print(id_number, "was chosen")
                conn = sqlite3.connect('todo.db')
                c = conn.cursor()
                c.execute("UPDATE todo SET status = ? WHERE id LIKE ?", ("0", id_number))
                conn.commit()
            if request.forms.get(f"status:{id_number}") == "open":
                print(id_number, "was open")
            else:
                print(id_number, "it failed")
    #checks to add a new row to the table
    if request.forms.get("add_button"):
        #collect parameters
        task = request.forms.get("new_task").strip()
        time = request.forms.get("new_time").strip()
        description = request.forms.get("new_description").strip()
        print("printing tasks:", task,time,description)
        #checks if all parameters (contents) are filled
        if task == "" or time == "" or description == "":
            pass
        else:
            conn = sqlite3.connect('todo.db')
            c = conn.cursor()
            c.execute("INSERT INTO todo (task, status, time, description) VALUES (?,?,?,?)", (task, "1", time, description))
            conn.commit()
    else:
        pass
    redirect('/')




@route('/test')
def test():
    return "<p>this works<p>"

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