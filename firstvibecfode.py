from flask import Flask, render_template_string, request, jsonify
import json
import os

app = Flask(__name__)

# File to store tasks
TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from JSON file"""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Save tasks to JSON file"""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Purple To-Do List</title>
    <style>
        /* Base Styles and Dark Purple Theme */
        body {
            background-color: #1a1226;
            color: #f1ebfa;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
            box-sizing: border-box;
        }

        .app-container {
            width: 100%;
            max-width: 450px;
            background-color: #261b38;
            padding: 24px;
            border-radius: 16px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
        }

        h1 {
            text-align: center;
            color: #b388ff;
            margin-top: 0;
            font-size: 28px;
        }

        .input-section {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }

        input[type="text"] {
            flex: 1;
            padding: 12px;
            border: 2px solid #4a356e;
            border-radius: 8px;
            background-color: #1a1226;
            color: #fff;
            font-size: 16px;
            outline: none;
            transition: border-color 0.2s;
        }

        input[type="text"]:focus {
            border-color: #b388ff;
        }

        button {
            padding: 12px 20px;
            background-color: #7c4dff;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: background-color 0.2s, transform 0.1s;
        }

        button:active {
            transform: scale(0.95);
            background-color: #651fff;
        }

        ul {
            list-style: none;
            padding: 0;
            margin: 0;
        }

        li {
            display: flex;
            align-items: center;
            justify-content: space-between;
            background-color: #32244a;
            padding: 14px;
            border-radius: 8px;
            margin-bottom: 10px;
            box-sizing: border-box;
        }
    </style>
</head>
<body>
    <div class="app-container">
        <h1>📝 My To-Do List</h1>
        <div class="input-section">
            <input type="text" id="taskInput" placeholder="Add a new task...">
            <button onclick="addTask()">Add</button>
        </div>
        <ul id="taskList"></ul>
    </div>

    <script>
        function loadTasks() {
            fetch('/api/tasks')
                .then(r => r.json())
                .then(tasks => {
                    document.getElementById('taskList').innerHTML = '';
                    tasks.forEach((task, i) => {
                        const li = document.createElement('li');
                        li.innerHTML = `
                            <span>${task}</span>
                            <button onclick="deleteTask(${i})">Delete</button>
                        `;
                        document.getElementById('taskList').appendChild(li);
                    });
                });
        }

        function addTask() {
            const input = document.getElementById('taskInput');
            if (input.value.trim()) {
                fetch('/api/tasks', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({task: input.value})
                }).then(() => {
                    input.value = '';
                    loadTasks();
                });
            }
        }

        function deleteTask(index) {
            fetch(`/api/tasks/${index}`, {method: 'DELETE'})
                .then(() => loadTasks());
        }

        loadTasks();
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/tasks')
def get_tasks():
    return jsonify(load_tasks())

@app.route('/api/tasks', methods=['POST'])
def add_task():
    data = request.json
    tasks = load_tasks()
    tasks.append(data['task'])
    save_tasks(tasks)
    return jsonify({'success': True})

@app.route('/api/tasks/<int:index>', methods=['DELETE'])
def delete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)