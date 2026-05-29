from flask import Flask, request, render_template_string

app = Flask(__name__)

# Data simulasi
employees = {
    "1": {"name": "Mario", "dept": "Engineering", "salary": "10000"},
    "2": {"name": "Sandy", "dept": "HR", "salary": "8000"}
}

@app.route('/search', methods=['GET'])
def search():
    # KERENTANAN 1: IDOR (Insecure Direct Object Reference)
    # Developer mengasumsikan pengguna hanya mencari berdasarkan nama, 
    # padahal aplikasi mengekspos ID karyawan secara langsung ke user.
    emp_id = request.args.get('id')
    
    # KERENTANAN 2: Reflected XSS (Cross-Site Scripting)
    # Developer mengasumsikan input 'name' aman untuk dirender langsung.
    name = request.args.get('name', 'Guest')
    
    result = employees.get(emp_id, None)
    
    template = f"<h1>Hasil Pencarian untuk: {name}</h1>"
    if result:
        template += f"<p>Karyawan: {result['name']} | Dept: {result['dept']}</p>"
    else:
        template += "<p>Tidak ditemukan.</p>"
        
    return render_template_string(template)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)