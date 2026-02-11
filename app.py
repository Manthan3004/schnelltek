from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# ---------- SQLite CONFIG ----------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///contacts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
# ----------------------------------

# ---------- DATABASE MODEL ----------
class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)
# ----------------------------------

# Create database file automatically
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        new_contact = Contact(name=name, email=email, message=message)
        db.session.add(new_contact)
        db.session.commit()

        return redirect(url_for('contact', success=True))

    success = request.args.get('success', False)
    return render_template('contact.html', success=success)

# ---------- ADMIN DASHBOARD ----------
@app.route('/admin')
def admin():
    users = Contact.query.all()
    return render_template('admin.html', users=users)

@app.route('/delete/<int:id>')
def delete_user(id):
    user = Contact.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for('admin'))
# ----------------------------------

if __name__ == '__main__':
    app.run(debug=True)
