from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    send_file,
    after_this_request
)

from werkzeug.utils import secure_filename

import os
import uuid

from config import (
    SECRET_KEY,
    UPLOAD_FOLDER,
    REPORT_FOLDER,
    ALLOWED_EXTENSIONS
)

# -----------------------------
# Import Project Modules
# -----------------------------
from models.transcriber import transcribe_audio
from models.segmentation import segment_topics
from models.summarizer import generate_summary
from utils.audio import get_audio_duration
from utils.preprocessing import create_pdf_report

# -----------------------------
# Flask App
# -----------------------------
app = Flask(__name__)

app.secret_key = SECRET_KEY

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# -----------------------------
# Allowed Extensions
# -----------------------------
def allowed_file(filename):
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# -----------------------------
# Clean Upload & Report Folders
# -----------------------------
def clean_folders():

    folders = [
        UPLOAD_FOLDER,
        REPORT_FOLDER
    ]

    for folder in folders:

        if not os.path.exists(folder):
            continue

        for file in os.listdir(folder):

            file_path = os.path.join(folder, file)

            try:

                if os.path.isfile(file_path):
                    os.remove(file_path)

            except Exception as e:

                print("Cleanup Error:", e)


# -----------------------------
# Login Page
# -----------------------------
@app.route("/")
def login():

    return render_template("login.html")


# -----------------------------
# Login
# -----------------------------
@app.route("/login", methods=["POST"])
def login_post():

    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "admin123":

        session["user"] = username

        return redirect(url_for("dashboard"))

    flash("Invalid Username or Password")

    return redirect(url_for("login"))


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard")
def dashboard():

    if "user" not in session:

        return redirect(url_for("login"))

    return render_template("dashboard.html")


# -----------------------------
# Process Audio
# -----------------------------
@app.route("/process", methods=["POST"])
def process():

    if "user" not in session:

        return redirect(url_for("login"))

    if "audio" not in request.files:

        flash("Please upload an audio file.")

        return redirect(url_for("dashboard"))

    file = request.files["audio"]

    if file.filename == "":

        flash("No file selected.")

        return redirect(url_for("dashboard"))

    if not allowed_file(file.filename):

        flash("Only MP3, WAV and M4A files are allowed.")

        return redirect(url_for("dashboard"))

    filename = secure_filename(file.filename)

    unique_name = str(uuid.uuid4()) + "_" + filename

    filepath = os.path.join(
        UPLOAD_FOLDER,
        unique_name
    )

    file.save(filepath)

    try:

        # Audio Information
        duration = get_audio_duration(filepath)

        # Whisper Transcription
        transcript = transcribe_audio(filepath)

        # Topic Segmentation
        topics = segment_topics(transcript)

        # Summary + Keywords
        summary, keywords = generate_summary(transcript)

        # Report Name
        report_name = (
            os.path.splitext(unique_name)[0] + ".pdf"
        )

        report_path = os.path.join(
            REPORT_FOLDER,
            report_name
        )

        # Create PDF
        create_pdf_report(
            report_path,
            transcript,
            summary,
            topics,
            keywords
        )

        # Delete Uploaded Audio
        if os.path.exists(filepath):

            os.remove(filepath)

        return render_template(

            "result.html",

            duration=duration,

            transcript=transcript,

            topics=topics,

            summary=summary,

            keywords=keywords,

            report=report_name

        )

    except Exception as e:

     print("ERROR:", e)

     if os.path.exists(filepath):
        os.remove(filepath)

    return f"<h2>Error:</h2><pre>{str(e)}</pre>"


# -----------------------------
# Download Report
# -----------------------------
@app.route("/download/<filename>")
def download(filename):

    path = os.path.join(REPORT_FOLDER, filename)

    @after_this_request
    def delete_file(response):

        try:

            if os.path.exists(path):

                os.remove(path)

        except Exception as e:

            print("Delete Error:", e)

        return response

    return send_file(
        path,
        as_attachment=True
    )


# -----------------------------
# Logout
# -----------------------------
@app.route("/logout")
def logout():

    session.clear()

    clean_folders()

    flash("Logged out successfully.")

    return redirect(url_for("login"))


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":

    clean_folders()

    app.run(
        debug=True
    )