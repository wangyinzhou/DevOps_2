from flask import Flask, render_template, redirect, url_for


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route('/')
    def index():
        return redirect(url_for('login'))

    @app.route('/login')
    def login():
        return render_template('login.html')

    @app.route('/dashboard')
    def dashboard():
        return render_template('dashboard.html', page='dashboard')

    @app.route('/network')
    def network():
        return render_template('network.html', page='network')

    @app.route('/upgrade')
    def upgrade():
        return render_template('upgrade.html', page='upgrade')

    @app.route('/firmware')
    def firmware():
        return render_template('firmware.html', page='firmware')

    @app.route('/jobs')
    def jobs():
        return render_template('jobs.html', page='jobs')

    return app
