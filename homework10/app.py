import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your_secret_key'


UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt'}
MAX_FILE_SIZE = 1024 * 1024  # 1MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE


if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    file_content = None
    filename = None
    
    if request.method == 'POST':

        if 'file' not in request.files:
            flash('Файл не був обраний')
            return redirect(request.url)
        
        file = request.files['file']
        

        if file.filename == '':
            flash('Файл не був обраний')
            return redirect(request.url)
        

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            

            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    file_content = f.read()
            except UnicodeDecodeError:

                try:
                    with open(filepath, 'r', encoding='cp1251') as f:
                        file_content = f.read()
                except:
                    flash('Не вдалося прочитати файл. Можлива проблема з кодуванням.')
                    file_content = None
            except Exception as e:
                flash(f'Помилка при читанні файлу: {str(e)}')
                file_content = None
            
            return render_template('index.html', file_content=file_content, filename=filename)
        else:
            flash('Дозволені лише текстові файли з розширенням .txt')
    
    return render_template('index.html', file_content=file_content, filename=filename)

if __name__ == '__main__':
    app.run(debug=True)