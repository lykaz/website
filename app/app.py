from flask import Flask, render_template, send_from_directory

app = Flask(__name__, template_folder='.', static_folder='./static', static_url_path='/')

@app.route('/')
def main():
  return render_template('index.html')

# https://github.com/ai-robots-txt/ai.robots.txt
@app.route('/robots.txt')
def robots():
  return send_from_directory(app.static_folder, 'robots.txt')

if __name__ == '__main__':
  app.run()
