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
    if request.get("add_button"):
        task = request.get("new_task").strip()
        time = request.get("new_time").strip()
        description = request.get("new_description").strip()
        print("printing tasks:", task,time,description)
        if task == "" or time == "" or description == "":
            print("reads this one:", task,time,description)
        else:
            conn = sqlite3.connect('todo.db')
            c = conn.cursor()
            c.execute("INSERT INTO todo (task, status, time, description) VALUES (?,?,?,?)", (task, "1", time, description))
            conn.commit()
    if request.get("submit:{}".format(id in ids)):
        print("seomthing's wrong")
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