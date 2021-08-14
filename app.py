import sqlite3
from bottle import route, run, debug, template, request, view, static_file, error

# only needed when you run Bottle on mod_wsgi
from bottle import default_app

def readall():
    conn = sqlite3.connect('todo.db')
    c = conn.cursor()
    c.execute("SELECT task, Time, Description FROM todo WHERE status LIKE '1'")
    result = c.fetchall()
    c.close()
    return result
    


#Run default home page
@route('/')
def home_page():
    IndexSorter = 0
    table = []
    row = readall()
    counter = 0
    if request.GET.save:
        while True:
            RequestedData = request.get("{}".format(counter))
        
            if RequestedData == None:
                break
            else:
                table.append(RequestedData)
                counter += 1
            print(table)
            conn = sqlite3.connect('todo.db')
            c = conn.cursor()
            c.execute("UPDATE todo SET task = ?, status = ?, time = ?, Description = ?, WHERE id LIKE ?", (edit, status, no))
            conn.commit()

    elif request.GET.add_button:
        task = request.GET.new_task.strip()
        time = request.GET.new_time.strip()
        description = request.GET.new_description.strip()
        print(description)
        conn = sqlite3.connect('todo.db')
        c = conn.cursor()
        c.execute("INSERT INTO todo (task, status, time, description) VALUES (?,?,?,?)", (task, "1", time, description))
        conn.commit()
    else:
        result = readall()
        output = template("home_page.tpl", rows=result)
        return output   
        pass
    result = readall()
    output = template("home_page.tpl", rows=result)
    return output 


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