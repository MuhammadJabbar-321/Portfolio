from flask import Flask, render_template, request, redirect

app = Flask(__name__, template_folder='templates')

projects = [
    {
        "name": "AI Voice Chatbot",
        "desc": "JARVIS-like chatbot with voice interaction",
        "tech": "Python, React"
    },
    {
        "name": "House Price Predictor",
        "desc": "ML model using scikit-learn",
        "tech": "Python"
    },
    {
        "name": "Doom Style Game",
        "desc": "2.5D FPS game using Pygame",
        "tech": "Python"
    }
]
@app.route("/resume")
def resume():
    return render_template("resume.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/projects')
def project_page():
    return render_template('projects.html', projects=projects)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')
        print(name, message)
        return redirect('/')
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
    