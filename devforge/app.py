import os
import re
from flask import (Flask, request, session, redirect, url_for, render_template, render_template_string, flash)

app = Flask(__name__)
app.secret_key = os.urandom(24)

app.config['ADMIN_USERNAME'] = os.environ.get('ADMIN_USERNAME', 'devforge_admin')
app.config['ADMIN_PASSWORD'] = os.environ.get('ADMIN_PASSWORD', 'Bl4ckF0rge#2026!')

_users = {}

_banner = {
    'src': '<p class="banner">📢 Welcome to DevForge! '
           'Share your projects and connect with developers worldwide.</p>'
}


def current_user():
    return session.get('username')

def is_admin():
    return session.get('role') == 'admin'


@app.route('/')
def index():
    return render_template('index.html', user=current_user())


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user():
        return redirect(url_for('dashboard'))

    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        confirm  = request.form.get('confirm',  '').strip()

        if not username or not password:
            error = 'All fields are required.'
        elif not re.match(r'^[a-zA-Z0-9_]{3,20}$', username):
            error = 'Username must be 3–20 alphanumeric characters.'
        elif password != confirm:
            error = 'Passwords do not match.'
        elif username in _users or username == app.config['ADMIN_USERNAME']:
            error = 'Username already taken.'
        else:
            _users[username] = password
            flash('Account created. Please log in.', 'success')
            return redirect(url_for('login'))

    return render_template('register.html', error=error, user=None)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user():
        return redirect(url_for('dashboard') if not is_admin() else url_for('admin'))

    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if (username == app.config['ADMIN_USERNAME']
                and password == app.config['ADMIN_PASSWORD']):
            session['username'] = username
            session['role']     = 'admin'
            return redirect(url_for('admin'))

        if username in _users and _users[username] == password:
            session['username'] = username
            session['role']     = 'user'
            return redirect(url_for('dashboard'))

        error = 'Invalid username or password.'

    return render_template('login.html', error=error, user=None)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


MAX_DISPLAY_LEN = 10

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if not current_user() or is_admin():
        return redirect(url_for('login'))

    preview = None
    error   = None

    if request.method == 'POST':
        display_name = request.form.get('display_name', '')

        if len(display_name) > MAX_DISPLAY_LEN:
            error = f'Display name must be {MAX_DISPLAY_LEN} characters or fewer.'
        else:
            try:
                src = (
                    "<div class='preview-card'>"
                    "<span class='tag'>@" + display_name + "</span>"
                    " will appear on your public profile."
                    "</div>"
                )
                preview = render_template_string(src)
            except Exception:
                error = 'Preview failed.'

    return render_template('dashboard.html',
                           user=current_user(),
                           preview=preview,
                           error=error,
                           limit=MAX_DISPLAY_LEN)


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if not is_admin():
        return redirect(url_for('login'))

    rendered = None

    if request.method == 'POST':
        _banner['src'] = request.form.get('banner_src', '')
        try:
            rendered = render_template_string(
                _banner['src'], user=session.get('username'))
        except Exception as exc:
            rendered = f'<pre class="error">Template error: {exc}</pre>'

    return render_template('admin.html',
                           user=current_user(),
                           banner_src=_banner['src'],
                           rendered=rendered)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
