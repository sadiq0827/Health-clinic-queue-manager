from flask import Flask, render_template, request, redirect, url_for
from collections import deque
from datetime import datetime

app = Flask(__name__)

# Global queue (FIFO) and counter
waiting_queue = deque()
patients_seen_today = 0

# ================== OOP CLASS ==================
class Patient:
    def __init__(self, name, age, condition):
        self.name = name
        self.age = age
        self.condition = condition
        self.registration_time = datetime.now()   # Requirement B: datetime

    def get_info(self):
        return f"{self.name} ({self.age} yrs) - {self.condition} | Registered: {self.registration_time.strftime('%H:%M:%S')}"

    def __str__(self):
        return self.get_info()

# ================== ROUTES ==================
@app.route('/', methods=['GET'])
def index():
    queue_list = list(waiting_queue)  # convert deque for template
    return render_template('index.html',
                           queue=queue_list,
                           seen=patients_seen_today)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        age = int(request.form.get('age'))
        condition = request.form.get('condition')

        new_patient = Patient(name, age, condition)
        waiting_queue.append(new_patient)   # Queue: FIFO
        return redirect(url_for('index'))

    return render_template('register.html')

@app.route('/serve', methods=['POST'])
def serve():
    global patients_seen_today
    if waiting_queue:
        served_patient = waiting_queue.popleft()  # FIFO removal
        patients_seen_today += 1
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)