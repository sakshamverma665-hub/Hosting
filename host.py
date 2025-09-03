# app.py
from flask import Flask, request, render_template_string, redirect, url_for
import os
import random
import string

app = Flask(__name__)

UPLOAD_DIR = "codes"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# Random slug generator
def generate_slug(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

# Add footer
def add_footer(code):
    footer_html = '''
    <footer>
        Owner: Saksham
    </footer>
    </body></html>
    '''
    if "</body>" in code:
        code = code.replace("</body>", footer_html)
    else:
        code += footer_html
    return code

# Hacker style CSS (responsive & mobile-friendly)
HACKER_STYLE = '''
<style>
body {
    background-color: #000;
    color: #00FF00;
    font-family: "Courier New", monospace;
    margin: 0;
    padding: 0;
}
.container {
    width: 90%;
    max-width: 800px;
    margin: auto;
    padding: 1rem;
}
h1 {
    text-align: center;
    color: #00FF00;
    text-shadow: 0 0 5px #00FF00;
}
textarea {
    width: 100%;
    height: 250px;
    background-color: #111;
    color: #00FF00;
    border: 1px solid #00FF00;
    padding: 10px;
    font-family: monospace;
    font-size: 14px;
    resize: vertical;
}
button {
    width: 100%;
    background-color: #000;
    color: #00FF00;
    border: 1px solid #00FF00;
    padding: 10px;
    cursor: pointer;
    font-family: monospace;
    font-size: 16px;
    margin-top: 10px;
    border-radius: 5px;
}
button:hover {
    background-color: #00FF00;
    color: #000;
    transition: 0.3s;
}
a {
    color: #00FF00;
    text-decoration: underline;
    word-break: break-all;
}
footer {
    text-align:center;
    margin-top:50px;
    padding:10px;
    color:#00FF00;
    border-top:1px solid #00FF00;
    font-family: monospace;
    position: relative;
}
@media (max-width: 600px) {
    textarea { height: 200px; font-size: 13px; }
    button { font-size: 14px; padding: 8px; }
}
</style>
'''

# Home page + upload form
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        code = request.form.get("code")
        code_with_footer = add_footer(code)
        slug = generate_slug()
        filename = os.path.join(UPLOAD_DIR, f"{slug}.html")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(code_with_footer)
        return redirect(url_for("view_code", slug=slug))
    
    html = f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Hacker Code Hosting</title>
        {HACKER_STYLE}
    </head>
    <body>
    <div class="container">
        <h1>Hacker Code Hosting</h1>
        <form method="post">
            <textarea name="code" placeholder="Paste your HTML/CSS/JS code here..."></textarea><br>
            <button type="submit">Upload & Get URL</button>
        </form>
        <footer>Owner: Saksham</footer>
    </div>
    </body>
    </html>
    '''
    return render_template_string(html)

# Hosted code page
@app.route("/<slug>")
def view_code(slug):
    filename = os.path.join(UPLOAD_DIR, f"{slug}.html")
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            code = f.read()
        return render_template_string(code)
    return render_template_string(f'''
        <h1>404 Not Found</h1>
        <footer>Owner: Saksham</footer>
    '''), 404

if __name__ == "__main__":
    app.run(debug=True)