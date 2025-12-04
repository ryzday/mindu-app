from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
from datetime import date
from database import init_db, save_mood, get_mood_history
from chatbot import chatbot
import pdfkit
import tempfile
from datetime import datetime
from flask import Response

# Daftar afirmasi motivasi
AFFIRMATIONS = [
    "Kamu cukup. Hari ini sudah cukup baik.",
    "Setiap langkah kecil tetap membawamu maju.",
    "Istirahat bukan kemalasan — itu bagian dari proses.",
    "Perasaanmu valid. Tidak apa-apa merasa begini.",
    "Kamu tidak sendiri. Ada yang peduli padamu.",
    "Hari ini mungkin berat, tapi kamu lebih kuat darinya."
]

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mindu-secret-key'

# Pastikan folder instance ada
os.makedirs('instance', exist_ok=True)
init_db()

@app.route('/')
def index():
    # Ambil afirmasi acak
    import random
    affirmation = random.choice(AFFIRMATIONS)
    return render_template('index.html', affirmation=affirmation)

@app.route('/save_mood', methods=['POST'])
def save_mood_route():
    data = request.get_json()
    mood = int(data['mood'])
    note = data.get('note', '')
    save_mood(mood, note)
    return jsonify({"success": True})

@app.route('/journal')
def journal():
    history = get_mood_history(14)  # 14 hari terakhir
    # Konversi mood jadi label
    mood_labels = {1: "Sedih", 2: "Cemas", 3: "Netral", 4: "Senang", 5: "Semangat"}
    mood_data = [mood for _, mood in history]
    dates = [d for d, _ in history]
    return render_template('journal.html', 
                           history=history, 
                           mood_labels=mood_labels,
                           mood_data=mood_data,
                           dates=dates)

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        user_msg = request.form['message']
        bot_response = chatbot.respond(user_msg)
        return jsonify({"response": bot_response})
    return render_template('chat.html')

@app.route('/export_pdf')
def export_pdf():
    history = get_mood_history(30)  # 30 hari
    mood_labels = {1: "Sedih", 2: "Cemas", 3: "Netral", 4: "Senang", 5: "Semangat"}
    
    # Buat HTML sederhana untuk PDF
    html_content = f"""
    <h1>Laporan Kesehatan Mental - MindU</h1>
    <p>Periode: {datetime.now().strftime('%d %B %Y')}</p>
    <h2>Riwayat Mood (30 Hari Terakhir)</h2>
    <ul>
    """
    for date, mood in sorted(history, key=lambda x: x[0], reverse=True):
        html_content += f"<li>{date}: {mood_labels[mood]}</li>"
    html_content += "</ul><p>✨ Terus jaga kesehatan mentalmu!</p>"

    # Generate PDF
    try:
        pdf = pdfkit.from_string(html_content, False)
        return Response(
            pdf,
            mimetype='application/pdf',
            headers={'Content-Disposition': 'attachment; filename=mindu_report.pdf'}
        )
    except Exception as e:
        return f"Error generating PDF: {str(e)}", 500
    
if __name__ == '__main__':
    app.run(debug=True)