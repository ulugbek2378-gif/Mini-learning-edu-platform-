from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mini Edu — Ta'lim platformasi</title>
<style>
*{box-sizing:border-box} body{margin:0;font-family:Arial,sans-serif;background:#f3f6fc;color:#172033}
header{background:linear-gradient(120deg,#173b83,#2878d0);color:white;padding:28px 7%;display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap}
header h1{margin:0;font-size:27px} header p{margin:7px 0 0;color:#dbeafe}
main{max-width:950px;margin:35px auto;padding:0 18px}
.hero{background:white;border-radius:18px;padding:28px;box-shadow:0 8px 28px #1d355712}
.hero h2{margin-top:0;font-size:25px}.muted{color:#667085;line-height:1.6}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}
label{display:block;font-weight:700;margin:13px 0 7px}
input,select{width:100%;padding:13px;border:1px solid #d6dce8;border-radius:10px;font-size:16px;background:white}
button{margin-top:20px;width:100%;border:0;border-radius:10px;padding:14px;background:#2463c7;color:white;font-size:16px;font-weight:700;cursor:pointer}
button:hover{background:#174b9f}
.result{margin-top:22px;padding:20px;border-radius:13px;background:#eaf2ff;border-left:5px solid #2878d0}
.result h3{margin:0 0 9px}.score{font-size:28px;font-weight:800;color:#174b9f}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px}
.card{background:white;padding:18px;border-radius:14px;box-shadow:0 5px 18px #1d35570d}
.card b{display:block;margin-bottom:7px}.card span{color:#667085;font-size:14px}
footer{text-align:center;padding:25px;color:#778196;font-size:13px}
@media(max-width:650px){.grid,.cards{grid-template-columns:1fr}header{padding:22px 18px}}
</style>
</head>
<body>
<header>
  <div><h1>📘 Mini Edu</h1><p>Bilim olish — kelajak sari qadam</p></div>
  <div>Ta'lim platformasi</div>
</header>
<main>
  <section class="hero">
    <h2>O'quvchi natijasini tekshirish</h2>
    <p class="muted">Ma'lumotlaringizni kiriting va test natijangizni hisoblang. Ushbu sahifa Python'dagi print(), if, elif va else operatorlari yordamida ishlaydi.</p>
    <form method="POST">
      <div class="grid">
        <div><label for="name">Ismingiz</label><input id="name" name="name" placeholder="Masalan, Ali" value="{{ name }}" required></div>
        <div><label for="subject">Fanni tanlang</label>
          <select id="subject" name="subject" required>
            {% for s in subjects %}<option value="{{ s }}" {% if subject == s %}selected{% endif %}>{{ s }}</option>{% endfor %}
          </select>
        </div>
      </div>
      <label for="score">Test bali (0 dan 100 gacha)</label>
      <input id="score" name="score" type="number" min="0" max="100" placeholder="Masalan, 85" value="{{ score }}" required>
      <button type="submit">Natijani hisoblash</button>
    </form>
    {% if result %}
    <div class="result">
      <h3>{{ result.title }}</h3>
      <p>{{ result.message }}</p>
      <div class="score">{{ result.score }} / 100</div>
      <p><b>{{ result.grade }}</b></p>
    </div>
    {% endif %}
    {% if error %}<div class="result"><b>{{ error }}</b></div>{% endif %}
  </section>
  <section class="cards">
    <div class="card"><b>📚 Fanlar</b><span>Matematika, fizika, ingliz tili va tarix.</span></div>
    <div class="card"><b>📝 Testlar</b><span>Bilimingizni ball orqali tekshiring.</span></div>
    <div class="card"><b>📈 Natijalar</b><span>Baholash shartlar asosida avtomatik amalga oshadi.</span></div>
  </section>
</main>
<footer>© 2026 Mini Edu — O'quv loyihasi</footer>
</body>
</html>
"""

SUBJECTS = ["Matematika", "Fizika", "Ingliz tili", "Tarix", "Informatika"]

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    name = ""
    subject = SUBJECTS[0]
    score = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        subject = request.form.get("subject", SUBJECTS[0])
        score = request.form.get("score", "").strip()

        if not name:
            error = "Iltimos, ismingizni kiriting."
        elif subject not in SUBJECTS:
            error = "Fan tanlovi noto'g'ri."
        else:
            try:
                points = int(score)
                if points < 0 or points > 100:
                    error = "Ball 0 dan 100 gacha bo'lishi kerak."
                else:
                    # if / elif / else: natijani baholash
                    if points >= 90:
                        grade = "A'lo"
                        message = "Ajoyib! Juda yuqori natija."
                    elif points >= 70:
                        grade = "Yaxshi"
                        message = "Yaxshi natija. Shu tarzda davom eting!"
                    elif points >= 50:
                        grade = "Qoniqarli"
                        message = "Asosiy bilimlar bor, yana mashq qiling."
                    else:
                        grade = "Qayta tayyorlanish kerak"
                        message = "Mavzularni takrorlab, yana urinib ko'ring."

                    result = {
                        "title": f"Salom, {name}!",
                        "message": f"{subject} fanidan natijangiz:",
                        "score": points,
                        "grade": grade
                    }

                    # print(): server terminaliga ma'lumot chiqaradi
                    print(f"Foydalanuvchi: {name} | Fan: {subject} | Ball: {points} | Baho: {grade}")
            except ValueError:
                error = "Ballni butun son ko'rinishida kiriting."

    return render_template_string(
        HTML, result=result, error=error, name=name,
        subject=subject, score=score, subjects=SUBJECTS
    )

if __name__ == "__main__":
    # print(): sayt ishga tushganini terminalda ko'rsatadi
    print("Mini Edu sayti ishga tushmoqda...")
    app.run(debug=True)
