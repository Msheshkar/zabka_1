from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/employment', methods=['GET', 'POST'])
def employment():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        position = request.form['position']
        qualification = request.form['qualification']
        experience = request.form['experience']

        print(name, email, phone, position, qualification, experience)

        return "Form Submitted Successfully ✅"

    return render_template('employment.html')

if __name__ == '__main__':
    app.run(debug=True)

    from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# About Page
@app.route('/about')
def about():
    return render_template('about.html')

# Services Page
@app.route('/services')
def services():
    return render_template('services.html')

# Employment Page
@app.route('/employment')
def employment():
    return render_template('employment.html')

# Contact Page (with form handling)
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        print("New Contact Form Submission:")
        print("Name:", name)
        print("Email:", email)
        print("Message:", message)

        return redirect('/')
    
    return render_template('contact.html')


if __name__ == "__main__":
    app.run(debug=True)