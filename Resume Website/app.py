import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename
from utils.extractor import extract_text
from utils.analyzer import analyze_resume

app = Flask(__name__)
app.secret_key = 'ai_resume_analyzer_secret'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'resume' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['resume']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
            
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Call analysis functions
            text = extract_text(filepath)
            analysis_results = analyze_resume(text)
            
            # Store results in session securely
            session['results'] = analysis_results
            
            return redirect(url_for('results'))
        else:
            flash('Invalid file format. Please upload PDF or DOCX.')
            return redirect(request.url)
            
    return render_template('upload.html')

@app.route('/results')
def results():
    analysis_results = session.get('results')
    if not analysis_results:
        return redirect(url_for('upload'))
    return render_template('results.html', results=analysis_results)

@app.route('/suggestions')
def suggestions():
    analysis_results = session.get('results')
    if not analysis_results:
        return redirect(url_for('upload'))
    return render_template('suggestions.html', suggestions=analysis_results.get('suggestions', []))

if __name__ == '__main__':
    app.run(debug=True)
