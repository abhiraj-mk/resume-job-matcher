from flask import Flask, request, jsonify, render_template
from resume_parser import extract_text
from matcher import extract_skills, match_jobs

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/match', methods=['POST'])
def match():
    text = ""

    # Try PDF first
    if 'resume' in request.files and request.files['resume'].filename != '':
        file = request.files['resume']
        try:
            text = extract_text(file)
        except Exception as e:
            return jsonify({"error": f"Could not read PDF: {str(e)}"}), 500

    # Fallback: manual text input
    manual_text = request.form.get('manual_text', '').strip()
    if manual_text:
        text += "\n" + manual_text

    if not text.strip():
        return jsonify({"error": "Could not extract text. Please paste your skills manually."}), 400

    skills = extract_skills(text)

    if not skills:
        return jsonify({
            "error": "No skills detected. Your PDF may be image-based. Please use the text box to paste your skills.",
            "raw_text_length": len(text)
        }), 400

    matches = match_jobs(skills)
    return jsonify({
        "skills_found": skills,
        "matches": matches
    })

if __name__ == '__main__':
    app.run(debug=True)
