from flask import Flask, request, render_template_string, session, redirect, url_for, send_file
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "super_secret_edutrack_key"

# --- 1. THE STUDENT LISTS ---
SEC_A_DATA = "5231421001:ABDUL ARIF|5231421002:ALLU RAGA TANMAI SHANMUKA CHAITANYA|5231421003:ALLURI HARSHAVEER|5231421004:ALLUVADA NAGA PRABHA PATNAIK|5231421005:AMBATI GEETHA DHANA SREE|5231421006:ANNAMREDDY SIVA KUMAR|5231421007:APPIKONDA VAMSI BABU|5231421008:BADDA GEETHIKA|5231421009:BANDARU MADHULIKA|5231421010:BANDI PREETAM|5231421012:BELLANA KUMAR NAIDU|5231421013:BHUPATHI JAYARAM|5231421014:BISAI KIRAN KUMAR|5231421015:BODA UMAMAHESWARA RAO|5231421016:BOTTA TEJESWARI|5231421017:BURI SRAVYA|5231421018:CHINTALAPUDI SHIVA|5231421020:DALIBOYINA LOHITH|5231421021:DAMINENI REVATHI|5231421022:DARAPUREDDI MADHU|5231421023:DARRU LOKESH VARDHAN|5231421024:DHANNANA LOKESH|5231421025:DHARMIREDDY DURGA VARA PRASAD|5231421026:DUVVI APPALA BHAVYA SRI|5231421027:GANDHAM MOUNIKA|5231421028:GEDDAPU AKHIL KUMAR|5231421029:GOLAGANA PAVAN KUMAR|5231421030:GOLUKONDA MEHER NAGA VINEELA|5231421031:GUGGILAPU JNANESH|5231421032:GUMMALA SIDDU|5231421034:GUNDA KALKIBHAGAVAN|5231421036:GURJALA PRABHAKAR|5231421037:HARIYALA AADESH|5231421038:ITHEMSETTI AYYAPPA|5231421039:JAMI KOUSIK|5231421040:JAMMANA KARTHIKEYA|5231421041:JAVADALA NISHANTH MILTON|5231421042:KARAVADI AVINASH REDDY|5231421043:KASALA RAHUL|5231421044:KASI SATHVIK|5231421045:KATTA SHYAM KUMAR|5231421047:KOLLE ANUHYA|5231421048:KOLLI DATTA SAI|5231421049:KOLLIVALASA PAVANI|5231421050:KONDAPALLI NAVYA|5231421051:KOPPIREDDI NAGA MOHINI PRASANNA|5231421052:KOTHAKOTA SNEHITH|5231421053:KUNA DEVISRI|5231421054:MADDALA YASASWINI|5231421055:MADDU GOWTHAM|5231421056:MADEM HIMABINDU|5231421057:MANDALA JAGADEESH|5231421058:MARISARLA SAI DEDEEPYA|5231421059:MARRAPU MANASA|5231421060:MOKARA SRIVARSHA|5231421061:MUDDADA SAI KUMAR|5231421062:MULAMPAKA NANI|5231421063:MUNGI RAJESH|5231421064:MUTLURI MANESHU|5231421137:PITHAVATH DILEEP NAIK|5231421138:PODILAPU PUJITHA|5231421139:PUKKALLA ROHIT|5231421140:RAYATHI RAJU|5231421141:SAGI JAYANTH VARMA RAJU|5231421142:SIRUSUPALLI GAYATHRI|5231421143:THANGETI BHAVANI PRASAD|5231421145:DOKKADI DEVA RAJU"
SEC_B_DATA = "5231421065:MUVVALA RAM SAI VARA PREETHAM|5231421066:MYLIPALLI SIVA SHANKAR|5231421067:NADIMPILLI SAIRAM VARMA|5231421068:NALLAJARLA G V N SATYA VIJAY|5231421069:NANDIKA SATYA CHAITANYA|5231421070:NAVEEN KUMAR G|5231421071:NEMALA PRAVALLIKA LAKSHMI|5231421072:PASI BHANU KISHORE|5231421073:PEDAGADI G S K D SUVARNA ANUPRIYA|5231421074:PEDDINTI VINESH|5231421075:PEDIREDLA JAHNAVI|5231421076:PEYYALA SUDHAKAR|5231421077:PILAKA LAXMI NARASIMHA REDDY|5231421078:POLAMARASETTY AKSHAYA|5231421079:POLAVARAPU V G VARA PRASAD|5231421080:PONNAPUVVU YERNI DURGA VIGNESH|5231421081:POSINA PRAVALIKA|5231421082:PYLA ASWINI|5231421083:RACHAMALLA DINESH BHUSHAN|5231421084:RAMADHENU V S S MOHIT VAMSI|5231421086:RAVURI S P KRISHNA MURTHY|5231421088:REDDI KOWSALYA|5231421089:ROKKAM BHARADWAJ|5231421090:SAGI SREE SASHANK VARMA|5231421091:SANAPALA CHIDVILAS|5231421092:SILARAPU GAYATHRI GEETHIKA|5231421094:SRIMATH T P R TEJASWINI|5231421095:SUNKARA R L RAVI GANESH|5231421096:SURADA UDAY R L R KRISHNA|5231421097:SURISETTY PUJITHA B V S GOWRI|5231421098:TAMMINAINA LIKHITHA|5231421099:TANANKI SAI JAGADEESH|5231421100:THALARI ABHISHEK|5231421101:UDDANGI KISHORE KUMAR|5231421102:UMMIDI KESAVA|5231421103:VADANA SAI PAVAN|5231421104:VADICHARLA AKANKSHA|5231421105:VANKAYALA GURUSRIRAMAPAVAN|5231421106:VANTRAPATI SASMITHA|5231421107:VELPURI MURALI MANOHAR|5231421108:WALTAIRE YASHWANTH|5231421109:YELURU HARSHITHA|5231421110:AMBALA DILEEP KUMAR|5231421111:ANDHAVARAPU MAHESWARA RAO|5231421112:ANISETTI R L VINAY|5231421113:BONI SRINIVASA RAO|5231421114:BONTHU ANURADHA|5231421115:BOTTA LOHITH MANIKANTA REDDY|5231421116:CHEKKA SRINIVASA RAHUL|5231421117:DABBIRU SAISWARUP|5231421118:DALLAVALASA KRISHNA KUMAR|5231421119:GORSA KUSUMA|5231421120:GUDLA LOKESH REDDY|5231421121:INAKOTI SHARAN KUMAR|5231421122:IRUVADA SANKARA RAO|5231421123:KANNURU DEVANAND|5231421124:KASARAPU TEJA|5231421125:KOLLI PRASAD|5231421126:KOMMU PARDHA SARADHI|5231421127:KOSANA JAIKAR REDDY|5231421128:KUPPILI V S SASANK|5231421129:MADABATHULA YASHASWINI|5231421130:MALLENA RUPESH|5231421131:MENDA GAYATRI|5231421132:MURAPAKA RAJU|5231421133:MUTCHAKARLA ABHIRAM|5231421134:MUVVALA H C SRIVATHSAV|5231421135:PANDA DEVI SRI|5231421136:PILLALA K S KUSHAAL|5231421144:VENKUMAHANTI RAJA MONIKA"

# --- NEW CONSOLIDATED MASTER DATABASE ---
MASTER_SECTIONS = {
    "3A": {"file": "3rd_Year_A_Attendance.xlsx", "data": SEC_A_DATA},
    "3B": {"file": "3rd_Year_B_Attendance.xlsx", "data": SEC_B_DATA}
}

# --- 2. DATABASE: FACULTY ---
# Added "section" to each class so the backend knows which master file to append to
FACULTY_DB = {
    "dsp": {
        "password": "dsp123",
        "name": "Prof. DSP",
        "role": "faculty",
        "classes": [
            {"id": "dsp_3a", "code": "DSP", "section": "3A", "title": "DSP - 3rd Year (A Section)"},
            {"id": "dsp_3b", "code": "DSP", "section": "3B", "title": "DSP - 3rd Year (B Section)"},
            {"id": "dsp_lab_3a", "code": "DSP LAB", "section": "3A", "title": "DSP LAB - 3rd Year (A Section)"},
            {"id": "dsp_lab_3b", "code": "DSP LAB", "section": "3B", "title": "DSP LAB - 3rd Year (B Section)"}
        ]
    },
    "mwe": {
        "password": "mwe123",
        "name": "Prof. MWE",
        "role": "faculty",
        "classes": [
            {"id": "mwe_3a", "code": "MWE", "section": "3A", "title": "MWE - 3rd Year (A Section)"},
            {"id": "mwe_3b", "code": "MWE", "section": "3B", "title": "MWE - 3rd Year (B Section)"},
            {"id": "mwe_lab_3a", "code": "MWE LAB", "section": "3A", "title": "MWE LAB - 3rd Year (A Section)"},
            {"id": "mwe_lab_3b", "code": "MWE LAB", "section": "3B", "title": "MWE LAB - 3rd Year (B Section)"}
        ]
    },
    "vlsi": {
        "password": "vlsi123",
        "name": "Prof. VLSI",
        "role": "faculty",
        "classes": [
            {"id": "vlsi_3a", "code": "VLSI", "section": "3A", "title": "VLSI - 3rd Year (A Section)"},
            {"id": "vlsi_3b", "code": "VLSI", "section": "3B", "title": "VLSI - 3rd Year (B Section)"}
        ]
    },
    "root": {
        "password": "root",
        "name": "HOD / Director",
        "role": "root"
    }
}

# --- HTML TEMPLATES ---

LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Faculty Login</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .login-box { background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 90%; max-width: 350px; text-align: center; }
        input { width: 90%; padding: 12px; margin: 10px 0; border: 1px solid #ccc; border-radius: 6px; }
        button { background: #1a237e; color: white; border: none; padding: 12px; width: 100%; border-radius: 6px; font-size: 16px; cursor: pointer; font-weight: bold; margin-top: 10px;}
        .error { color: red; font-size: 14px; margin-bottom: 10px; }
        .student-link { display: block; margin-top: 25px; font-size: 15px; color: #1a237e; text-decoration: none; font-weight: bold; border-top: 1px solid #eee; padding-top: 20px;}
    </style>
</head>
<body>
    <div class="login-box">
        <h2 style="color: #1a237e; margin-top:0;">Wireless Attendance</h2>
        <p style="color: #666; font-size: 14px; margin-bottom: 20px;">Faculty Login Portal</p>
        {% if error %}<div class="error">{{ error }}</div>{% endif %}
        <form method="POST">
            <input type="text" name="username" placeholder="Username" required>
            <input type="password" name="password" placeholder="Password" required>
            <button type="submit">Secure Login</button>
        </form>
        <a href="/student" class="student-link">👨‍🎓 Are you a Student? Click Here</a>
    </div>
</body>
</html>
"""

STUDENT_LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Student Portal</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .login-box { background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 90%; max-width: 350px; text-align: center; border-top: 6px solid #4CAF50;}
        input { width: 90%; padding: 12px; margin: 10px 0; border: 1px solid #ccc; border-radius: 6px; font-size: 16px; text-align: center; letter-spacing: 1px;}
        button { background: #4CAF50; color: white; border: none; padding: 12px; width: 100%; border-radius: 6px; font-size: 16px; cursor: pointer; font-weight: bold; margin-top: 10px;}
        .error { color: red; font-size: 14px; margin-bottom: 10px; }
        .back-link { display: block; margin-top: 20px; font-size: 14px; color: #666; text-decoration: none; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2 style="color: #333; margin-top:0;">Student Portal</h2>
        <p style="color: #666; font-size: 14px; margin-bottom: 20px;">Check your live attendance</p>
        {% if error %}<div class="error">{{ error }}</div>{% endif %}
        <form action="/student/dashboard" method="POST">
            <input type="text" name="roll_no" placeholder="Enter Roll Number" required>
            <button type="submit">View My Attendance</button>
        </form>
        <a href="/" class="back-link">&larr; Back to Faculty Login</a>
    </div>
</body>
</html>
"""

STUDENT_DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>My Attendance</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; margin: 0; padding-top: 40px; text-align: center; }
        .card { background: white; padding: 30px; border-radius: 12px; width: 90%; max-width: 400px; margin: auto; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        .name { font-size: 20px; font-weight: bold; color: #333; margin-bottom: 5px; }
        .roll { color: #666; margin-top: 0; letter-spacing: 1px; }
        
        .progress-circle { 
            width: 160px; height: 160px; border-radius: 50%; 
            background: conic-gradient({{ color }} {{ percentage }}%, #e0e0e0 0); 
            display: flex; align-items: center; justify-content: center; 
            margin: 30px auto; box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        }
        .inner-circle { 
            width: 130px; height: 130px; border-radius: 50%; 
            background: white; display: flex; align-items: center; justify-content: center; 
            font-size: 32px; font-weight: bold; color: {{ color }}; 
        }
        
        .stats { display: flex; justify-content: space-around; margin-top: 20px; border-top: 1px solid #eee; padding-top: 20px; }
        .stat-box h4 { margin: 0; color: #333; font-size: 22px; }
        .stat-box p { margin: 5px 0 0 0; color: #666; font-size: 14px; }
        .back-btn { display: inline-block; margin-top: 30px; background: #333; color: white; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: bold; }
    </style>
</head>
<body>
    <div class="card">
        <div class="name">{{ name }}</div>
        <div class="roll">{{ roll_no }}</div>
        
        <div class="progress-circle">
            <div class="inner-circle">{{ percentage }}%</div>
        </div>
        
        <div style="color: {{ color }}; font-weight: bold; margin-bottom: 10px;">
            {% if percentage >= 75 %} ✅ Safe Zone {% else %} ⚠️ Low Attendance Warning {% endif %}
        </div>
        
        <div class="stats">
            <div class="stat-box">
                <h4>{{ attended }}</h4>
                <p>Classes Attended</p>
            </div>
            <div class="stat-box">
                <h4>{{ total }}</h4>
                <p>Total Classes</p>
            </div>
        </div>
        
        <a href="/student" class="back-btn">Check Another Roll No</a>
    </div>
</body>
</html>
"""

DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Faculty Dashboard</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; margin: 0; }
        header { background: #1a237e; color: white; padding: 20px; text-align: center; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; padding: 20px; max-width: 1000px; margin: auto; }
        .card { background: white; padding: 25px; border-radius: 12px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); text-align: center; cursor: pointer; text-decoration: none; color: #333; transition: 0.3s; border-left: 5px solid #1a237e; }
        .card:hover { transform: translateY(-5px); box-shadow: 0 8px 20px rgba(0,0,0,0.15); }
        .card h3 { margin: 0; color: #1a237e; }
        .logout { display: block; width: 150px; margin: 20px auto; text-align: center; padding: 10px; background: #f44336; color: white; text-decoration: none; border-radius: 6px; font-weight: bold; }
    </style>
</head>
<body>
    <header>
        <h2 style="margin:0;">Welcome, {{ name }}</h2>
        <p style="margin:5px 0 0 0; font-size: 14px;">Select a class to mark attendance</p>
    </header>
    <div class="grid">
        {% for cls in classes %}
            <a href="/attendance/{{ cls.id }}" class="card">
                <h3>{{ cls.title }}</h3>
            </a>
        {% endfor %} 
    </div>
    <a href="/logout" class="logout">Log Out</a>
</body>
</html>
"""

ROOT_DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Master Admin Dashboard</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; margin: 0; }
        header { background: #8e24aa; color: white; padding: 20px; text-align: center; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; padding: 20px; max-width: 1000px; margin: auto; }
        .card { background: white; padding: 25px; border-radius: 12px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); text-align: center; cursor: pointer; text-decoration: none; color: #333; transition: 0.3s; border-left: 5px solid #8e24aa; display: flex; align-items: center; justify-content: center; flex-direction: column;}
        .card:hover { transform: translateY(-5px); box-shadow: 0 8px 20px rgba(0,0,0,0.15); }
        .card h3 { margin: 10px 0 0 0; color: #333; font-size: 16px; word-break: break-all;}
        .icon { font-size: 40px; margin-bottom: 10px; }
        .logout { display: block; width: 150px; margin: 20px auto; text-align: center; padding: 10px; background: #f44336; color: white; text-decoration: none; border-radius: 6px; font-weight: bold; }
        .empty { text-align: center; color: #666; width: 100%; grid-column: 1 / -1; margin-top: 40px;}
    </style>
</head>
<body>
    <header>
        <h2 style="margin:0;">Welcome, {{ name }}</h2>
        <p style="margin:5px 0 0 0; font-size: 14px;">Master Database Access</p>
    </header>
    <div style="text-align: center; margin-top: 20px; color: #666; font-weight: bold;">
        Click on any file to download the Excel Ledger
    </div>
    <div class="grid">
        {% for file in files %}
            <a href="/download/{{ file }}" class="card">
                <div class="icon">📊</div>
                <h3>{{ file }}</h3>
            </a>
        {% else %}
            <div class="empty"><h3>No attendance records generated yet.</h3></div>
        {% endfor %} 
    </div>
    <a href="/logout" class="logout">Log Out</a>
</body>
</html>
"""

ATTENDANCE_HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ title }}</title>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; margin: 0; text-align: center; }
        header { background: #1a237e; color: white; padding: 15px; position: sticky; top: 0; z-index: 100; }
        .container { width: 95%; max-width: 600px; background: white; margin: 20px auto; border-radius: 12px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); padding-bottom: 20px; }
        .stu-row { display: flex; justify-content: space-between; align-items: center; padding: 12px 15px; border-bottom: 1px solid #eee; }
        
        .switch { position: relative; display: inline-block; width: 60px; height: 30px; }
        .switch input { opacity: 0; width: 0; height: 0; }
        .slider { position: absolute; cursor: pointer; top: 0; left: 0; right: 0; bottom: 0; background-color: #f44336; transition: .4s; border-radius: 34px; box-shadow: inset 0 2px 5px rgba(0,0,0,0.2); }
        .slider:before { position: absolute; content: "A"; color: #f44336; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: bold; height: 22px; width: 22px; left: 4px; bottom: 4px; background-color: white; transition: .4s; border-radius: 50%; }
        input:checked + .slider { background-color: #4CAF50; }
        input:checked + .slider:before { transform: translateX(30px); content: "P"; color: #4CAF50; }
        
        .footer { position: fixed; bottom: 0; width: 100%; background: white; padding: 15px; border-top: 1px solid #ddd; display: flex; justify-content: center; gap: 15px; }
        button { background: #1a237e; color: white; border: none; padding: 12px 30px; border-radius: 6px; font-weight: bold; cursor: pointer; }
        .back-btn { background: #757575; color: white; text-decoration: none; padding: 12px 20px; border-radius: 6px; font-weight: bold; }
    </style>
</head>
<body>
    <header><h3 style="margin:0;">{{ title }}</h3></header>
    
    <div class="container" id="stu-list"></div>
    <div style="height:80px;"></div>
    
    <div class="footer">
        <a href="/dashboard" class="back-btn">&larr; Back</a>
        <button onclick="send()">Submit Attendance</button>
    </div>
    
    <script>
        const raw = "{{ student_data }}"; 
        const subjectCode = "{{ class_code }}"; 
        const sectionId = "{{ section }}"; 
        
        let list = document.getElementById('stu-list');
        raw.split('|').forEach((s, i) => {
            let p = s.split(':');
            list.innerHTML += `
                <div class="stu-row"> 
                    <div style="text-align:left;font-size:14px;"><b>${p[1]}</b><br><span style="color:#666;">${p[0]}</span></div> 
                    <label class="switch"><input type="checkbox" id="s-${i}" checked><span class="slider"></span></label> 
                </div>`;
        });
        
        function send(){
            let res = "";
            let totalStudents = raw.split('|').length; 
            
            for(let i=0; i<totalStudents; i++) {
                res += document.getElementById('s-'+i).checked ? "1" : "0";
            }
            
            // Send the Section ID instead of the Class ID
            fetch(`/submit?section=${sectionId}&code=${encodeURIComponent(subjectCode)}&data=${res}`)
            .then(response => {
                if(response.ok) {
                    alert("✅ Attendance Saved Successfully!");
                    window.location.href = "/dashboard";
                }
            }).catch(() => alert("❌ Error saving data"));
        }
    </script>
</body>
</html>
"""

# --- FLASK ROUTES ---

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username').lower()
        password = request.form.get('password')
        
        if username in FACULTY_DB and FACULTY_DB[username]['password'] == password:
            session['username'] = username 
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid Credentials. Please try again."
            
    return render_template_string(LOGIN_HTML, error=error)

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
        
    username = session['username']
    
    if username not in FACULTY_DB:
        session.pop('username', None)
        return redirect(url_for('login'))
        
    user_data = FACULTY_DB[username]
    
    if user_data.get('role') == 'root':
        # Only search for files ending in _Attendance.xlsx 
        excel_files = [f for f in os.listdir('.') if f.endswith('_Attendance.xlsx')]
        return render_template_string(ROOT_DASHBOARD_HTML, name=user_data['name'], files=excel_files)
        
    return render_template_string(DASHBOARD_HTML, name=user_data['name'], classes=user_data.get('classes', []))

@app.route('/attendance/<class_id>')
def attendance(class_id):
    if 'username' not in session or FACULTY_DB[session['username']].get('role') == 'root':
        return redirect(url_for('login'))
        
    user_data = FACULTY_DB[session['username']]
    class_info = next((item for item in user_data['classes'] if item['id'] == class_id), None)
    
    if not class_info:
        return "Class not found", 404
        
    class_title = class_info['title']
    class_code = class_info['code']
    section = class_info['section'] # Get the specific section (3A or 3B)
    
    # Load the correct master student list
    student_data = MASTER_SECTIONS[section]['data']
    
    return render_template_string(ATTENDANCE_HTML, title=class_title, section=section, class_code=class_code, student_data=student_data)

@app.route('/submit', methods=['GET'])
def submit_attendance():
    data = request.args.get('data') 
    section = request.args.get('section') # E.g., "3A" or "3B"
    subject_code = request.args.get('code', 'SUB')
    
    if data and section in MASTER_SECTIONS:
        # Save to the specific Master Excel File
        excel_file = MASTER_SECTIONS[section]['file']
        timestamp = datetime.now().strftime("%Y-%m-%d %I:%M %p")
        attendance_status = ['P' if char == '1' else 'A' for char in data]
        
        try:
            if not os.path.exists(excel_file):
                # Create the file with the Master Section list
                students = [{"Roll No": item.split(':')[0], "Name": item.split(':')[1]} for item in MASTER_SECTIONS[section]['data'].split('|')]
                df = pd.DataFrame(students)
            else:
                df = pd.read_excel(excel_file)
            
            if "LAB" in subject_code.upper():
                df[f"{subject_code} P1 ({timestamp})"] = attendance_status
                df[f"{subject_code} P2 ({timestamp})"] = attendance_status
                df[f"{subject_code} P3 ({timestamp})"] = attendance_status
                print(f"✅ SUCCESS: Saved 3 Lab Periods to {excel_file}")
            else:
                df[f"{subject_code} ({timestamp})"] = attendance_status
                print(f"✅ SUCCESS: Saved {subject_code} to {excel_file}")
                
            df.to_excel(excel_file, index=False)
            return "OK", 200
        except Exception as e:
            print(f"❌ ERROR: {e}")
            return "Error", 500
    return "Error", 400

@app.route('/download/<filename>')
def download_file(filename):
    if 'username' not in session or FACULTY_DB[session['username']].get('role') != 'root':
        return "Unauthorized Access", 403
        
    if not filename.endswith('_Attendance.xlsx') or '/' in filename or '\\' in filename:
        return "Invalid file request", 400
        
    file_path = os.path.join(os.getcwd(), filename)
    
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    else:
        return "File not found on server", 404

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# 2. STUDENT ROUTES
@app.route('/student')
def student_login():
    return render_template_string(STUDENT_LOGIN_HTML)

@app.route('/student/dashboard', methods=['POST'])
def student_dashboard():
    roll_no = request.form.get('roll_no').strip()
    
    total_sessions = 0
    total_present = 0
    student_name = "Unknown Student"
    found = False
    
    try:
        # Still scans all Excel files, but now there are only two!
        for filename in os.listdir('.'):
            if filename.endswith('_Attendance.xlsx'):
                df = pd.read_excel(filename)
                df['Roll No'] = df['Roll No'].astype(str)
                student_row = df[df['Roll No'] == roll_no]
                
                if not student_row.empty:
                    found = True
                    student_name = student_row['Name'].values[0]
                    session_cols = df.columns[2:]
                    total_sessions += len(session_cols)
                    
                    for col in session_cols:
                        if student_row[col].values[0] == 'P':
                            total_present += 1
                            
        if not found:
            return render_template_string(STUDENT_LOGIN_HTML, error="Roll Number not found in any class records.")
            
        if total_sessions == 0:
            return render_template_string(STUDENT_LOGIN_HTML, error="No classes have been recorded for you yet.")
            
        percentage = int(round((total_present / total_sessions) * 100, 0))
        color = "#4CAF50" if percentage >= 75 else "#f44336" 
        
        return render_template_string(STUDENT_DASHBOARD_HTML, 
                                      name=student_name, 
                                      roll_no=roll_no, 
                                      percentage=percentage, 
                                      attended=total_present, 
                                      total=total_sessions,
                                      color=color)
                                      
    except Exception as e:
        print(f"Error reading Excel files: {e}")
        return render_template_string(STUDENT_LOGIN_HTML, error="System error reading records.")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)