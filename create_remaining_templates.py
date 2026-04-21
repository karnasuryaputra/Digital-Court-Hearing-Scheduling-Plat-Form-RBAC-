import os
os.makedirs('templates/client', exist_ok=True)

# Remaining lawyer templates
lawyer_templates = {
    'templates/lawyer/schedule_consultations.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Schedule Consultations - Lawyer</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <nav class="navbar">
        <div class="navbar-container">
            <a href="{{ url_for('lawyer_dashboard') }}" class="navbar-brand">Court Scheduler</a>
            <ul class="navbar-menu">
                <li><a href="{{ url_for('lawyer_dashboard') }}">Dashboard</a></li>
                <li><a href="{{ url_for('view_cases') }}">My Cases</a></li>
                <li><a href="{{ url_for('upload_files') }}">Upload Files</a></li>
                <li><a href="{{ url_for('download_files') }}">Files</a></li>
                <li><a href="{{ url_for('schedule_consultations') }}">Consultations</a></li>
                <li><a href="{{ url_for('court_info') }}">Court Info</a></li>
                <li><a href="{{ url_for('logout') }}" class="btn btn-primary">Logout</a></li>
            </ul>
        </div>
    </nav>

    <div class="container">
        <h1>Schedule Consultations</h1>
        <p style="color: var(--text-secondary); font-size: 1.1rem; margin-bottom: 40px;">
            Schedule consultation appointments with your clients.
        </p>

        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        <div class="card">
            <div class="card-header">
                <h2>Schedule New Consultation</h2>
            </div>
            <form method="POST" action="{{ url_for('schedule_consultations') }}">
                <div class="form-group">
                    <label class="form-label" for="client_id">Select Client</label>
                    <select id="client_id" name="client_id" class="form-select" required>
                        <option value="">Choose a client</option>
                        {% for client in clients %}
                            <option value="{{ client.id }}">{{ client.name }} ({{ client.email }})</option>
                        {% endfor %}
                    </select>
                </div>

                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                    <div class="form-group">
                        <label class="form-label" for="appointment_date">Appointment Date</label>
                        <input type="date" id="appointment_date" name="appointment_date" class="form-control" required>
                    </div>

                    <div class="form-group">
                        <label class="form-label" for="appointment_time">Appointment Time</label>
                        <input type="time" id="appointment_time" name="appointment_time" class="form-control" required>
                    </div>
                </div>

                <div class="form-group">
                    <label class="form-label" for="purpose">Consultation Purpose</label>
                    <textarea id="purpose" name="purpose" class="form-control" 
                              placeholder="Brief description of the consultation topic" required></textarea>
                </div>

                <button type="submit" class="btn btn-primary">Schedule Consultation</button>
            </form>
        </div>

        <div class="card">
            <div class="card-header">
                <h2>My Scheduled Consultations</h2>
            </div>
            <div class="table-container">
                <table class="table">
                    <thead>
                        <tr>
                            <th>Client</th>
                            <th>Date & Time</th>
                            <th>Purpose</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% if appointments %}
                            {% for apt in appointments %}
                                <tr>
                                    <td>{{ apt.client_id }}</td>
                                    <td>{{ apt.appointment_date }} @ {{ apt.appointment_time }}</td>
                                    <td>{{ apt.purpose }}</td>
                                    <td><span class="badge badge-success">{{ apt.status }}</span></td>
                                </tr>
                            {% endfor %}
                        {% else %}
                            <tr>
                                <td colspan="4" style="text-align: center; color: var(--text-secondary);">
                                    No consultations scheduled yet.
                                </td>
                            </tr>
                        {% endif %}
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</body>
</html>''',

    'templates/lawyer/court_info.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Court Information - Lawyer</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <nav class="navbar">
        <div class="navbar-container">
            <a href="{{ url_for('lawyer_dashboard') }}" class="navbar-brand">Court Scheduler</a>
            <ul class="navbar-menu">
                <li><a href="{{ url_for('lawyer_dashboard') }}">Dashboard</a></li>
                <li><a href="{{ url_for('view_cases') }}">My Cases</a></li>
                <li><a href="{{ url_for('upload_files') }}">Upload Files</a></li>
                <li><a href="{{ url_for('download_files') }}">Files</a></li>
                <li><a href="{{ url_for('schedule_consultations') }}">Consultations</a></li>
                <li><a href="{{ url_for('court_info') }}">Court Info</a></li>
                <li><a href="{{ url_for('logout') }}" class="btn btn-primary">Logout</a></li>
            </ul>
        </div>
    </nav>

    <div class="container">
        <h1>Court Information</h1>
        <p style="color: var(--text-secondary); font-size: 1.1rem; margin-bottom: 40px;">
            View hearing schedules and messages from court administration.
        </p>

        <div class="card">
            <div class="card-header">
                <h2>Hearing Schedules</h2>
            </div>
            <div class="timeline">
                {% if hearings %}
                    {% for hearing in hearings %}
                        <div class="timeline-item">
                            <div class="timeline-content">
                                <div class="timeline-date">{{ hearing.hearing_date }} at {{ hearing.hearing_time }}</div>
                                <h3 style="font-size: 1.1rem; margin-bottom: 8px;">Case {{ hearing.case_number }}</h3>
                                <p style="color: var(--text-secondary); margin-bottom: 8px;">
                                    <strong>Location:</strong> {{ hearing.location }}<br>
                                    <strong>Judge:</strong> {{ hearing.judge }}
                                </p>
                                {% if hearing.notes %}
                                    <p style="color: var(--text-secondary); font-size: 0.9rem;">
                                        {{ hearing.notes }}
                                    </p>
                                {% endif %}
                            </div>
                        </div>
                    {% endfor %}
                {% else %}
                    <p style="color: var(--text-secondary);">No hearings scheduled for your cases.</p>
                {% endif %}
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <h2>Messages from Court</h2>
            </div>
            {% if messages %}
                {% for msg in messages %}
                    <div style="padding: 16px; background: var(--neutral-cream); border-radius: 8px; margin-bottom: 16px; border-left: 4px solid var(--accent-gold);">
                        <div style="display: flex; justify-content: between; align-items: center; margin-bottom: 12px;">
                            <strong style="color: var(--primary-navy);">From: Court Administration</strong>
                            {% if msg.is_encrypted %}
                                <span class="badge badge-success" style="margin-left: auto;">🔐 Encrypted</span>
                            {% endif %}
                        </div>
                        <div style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 8px;">
                            {{ msg.sent_at[:16] }}
                        </div>
                        <div style="padding: 12px; background: white; border-radius: 4px; line-height: 1.8;">
                            {% if msg.is_encrypted and msg.decrypted_message %}
                                {{ msg.decrypted_message }}
                            {% else %}
                                {{ msg.message }}
                            {% endif %}
                        </div>
                    </div>
                {% endfor %}
            {% else %}
                <p style="color: var(--text-secondary); text-align: center; padding: 20px 0;">
                    No messages from court yet.
                </p>
            {% endif %}
        </div>
    </div>
</body>
</html>'''
}

# Client templates
client_templates = {
    'templates/client/dashboard.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Client Dashboard</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <nav class="navbar">
        <div class="navbar-container">
            <a href="{{ url_for('client_dashboard') }}" class="navbar-brand">Court Scheduler</a>
            <ul class="navbar-menu">
                <li><a href="{{ url_for('client_dashboard') }}">Dashboard</a></li>
                <li><a href="{{ url_for('case_status') }}">Case Status</a></li>
                <li><a href="{{ url_for('upload_documents') }}">Upload Docs</a></li>
                <li><a href="{{ url_for('client_download_files') }}">Files</a></li>
                <li><a href="{{ url_for('schedule_appointments') }}">Appointments</a></li>
                <li><a href="{{ url_for('hearing_dates') }}">Hearings</a></li>
                <li><a href="{{ url_for('logout') }}" class="btn btn-primary">Logout</a></li>
            </ul>
        </div>
    </nav>

    <div class="container">
        <h1>Client Dashboard</h1>
        <p style="color: var(--text-secondary); font-size: 1.1rem; margin-bottom: 40px;">
            Welcome, {{ current_user.name }}! Track your case progress here.
        </p>

        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }}">{{ message }}</div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        <div class="dashboard-grid">
            <div class="stat-card">
                <div class="stat-icon">📁</div>
                <div class="stat-value">{{ cases|length }}</div>
                <div class="stat-label">My Cases</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">📄</div>
                <div class="stat-value">{{ files|length }}</div>
                <div class="stat-label">Documents</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">📅</div>
                <div class="stat-value">{{ appointments|length }}</div>
                <div class="stat-label">Appointments</div>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <h2>My Cases</h2>
            </div>
            <div class="table-container">
                <table class="table">
                    <thead>
                        <tr>
                            <th>Case Number</th>
                            <th>Title</th>
                            <th>Status</th>
                            <th>Created</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% if cases %}
                            {% for case in cases %}
                                <tr>
                                    <td><strong>{{ case.case_number }}</strong></td>
                                    <td>{{ case.title }}</td>
                                    <td><span class="badge badge-success">{{ case.status }}</span></td>
                                    <td>{{ case.created_at[:10] }}</td>
                                </tr>
                            {% endfor %}
                        {% else %}
                            <tr>
                                <td colspan="4" style="text-align: center; color: var(--text-secondary);">
                                    No cases assigned yet.
                                </td>
                            </tr>
                        {% endif %}
                    </tbody>
                </table>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <h2>Upcoming Appointments</h2>
            </div>
            <div class="table-container">
                <table class="table">
                    <thead>
                        <tr>
                            <th>Date & Time</th>
                            <th>Lawyer</th>
                            <th>Purpose</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% if appointments %}
                            {% for apt in appointments %}
                                <tr>
                                    <td>{{ apt.appointment_date }} @ {{ apt.appointment_time }}</td>
                                    <td>{{ apt.lawyer_id }}</td>
                                    <td>{{ apt.purpose }}</td>
                                    <td><span class="badge badge-info">{{ apt.status }}</span></td>
                                </tr>
                            {% endfor %}
                        {% else %}
                            <tr>
                                <td colspan="4" style="text-align: center; color: var(--text-secondary);">
                                    No appointments scheduled.
                                </td>
                            </tr>
                        {% endif %}
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</body>
</html>''',

    'templates/client/case_status.html': '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Case Status - Client</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <nav class="navbar">
        <div class="navbar-container">
            <a href="{{ url_for('client_dashboard') }}" class="navbar-brand">Court Scheduler</a>
            <ul class="navbar-menu">
                <li><a href="{{ url_for('client_dashboard') }}">Dashboard</a></li>
                <li><a href="{{ url_for('case_status') }}">Case Status</a></li>
                <li><a href="{{ url_for('upload_documents') }}">Upload Docs</a></li>
                <li><a href="{{ url_for('client_download_files') }}">Files</a></li>
                <li><a href="{{ url_for('schedule_appointments') }}">Appointments</a></li>
                <li><a href="{{ url_for('hearing_dates') }}">Hearings</a></li>
                <li><a href="{{ url_for('logout') }}" class="btn btn-primary">Logout</a></li>
            </ul>
        </div>
    </nav>

    <div class="container">
        <h1>Case Status</h1>
        <p style="color: var(--text-secondary); font-size: 1.1rem; margin-bottom: 40px;">
            Detailed information about your cases.
        </p>

        {% if cases %}
            {% for case in cases %}
                <div class="card">
                    <div class="card-header">
                        <h2>{{ case.case_number }}</h2>
                    </div>
                    <h3 style="margin-bottom: 16px;">{{ case.title }}</h3>
                    <p style="color: var(--text-secondary); margin-bottom: 16px; line-height: 1.8;">
                        {{ case.description }}
                    </p>
                    <div style="display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 24px;">
                        <div>
                            <strong>Status:</strong> 
                            <span class="badge badge-success">{{ case.status }}</span>
                        </div>
                        <div>
                            <strong>Created:</strong> {{ case.created_at[:10] }}
                        </div>
                        <div>
                            <strong>Lawyer ID:</strong> {{ case.lawyer_id }}
                        </div>
                    </div>
                    
                    <h4 style="margin-bottom: 16px;">Associated Hearings</h4>
                    {% set case_hearings = hearings|selectattr('case_number', 'equalto', case.case_number)|list %}
                    {% if case_hearings %}
                        <div class="timeline">
                            {% for hearing in case_hearings %}
                                <div class="timeline-item">
                                    <div class="timeline-content">
                                        <div class="timeline-date">{{ hearing.hearing_date }} at {{ hearing.hearing_time }}</div>
                                        <p style="color: var(--text-secondary); margin-bottom: 8px;">
                                            <strong>Location:</strong> {{ hearing.location }}<br>
                                            <strong>Judge:</strong> {{ hearing.judge }}
                                        </p>
                                    </div>
                                </div>
                            {% endfor %}
                        </div>
                    {% else %}
                        <p style="color: var(--text-secondary);">No hearings scheduled for this case yet.</p>
                    {% endif %}
                </div>
            {% endfor %}
        {% else %}
            <div class="card">
                <p style="text-align: center; color: var(--text-secondary); padding: 40px 0;">
                    No cases assigned to you yet.
                </p>
            </div>
        {% endif %}
    </div>
</body>
</html>'''
}

# Write all templates
all_templates = {**lawyer_templates, **client_templates}
for filepath, content in all_templates.items():
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"Created {filepath}")
