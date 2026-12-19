
import os
import io

from flask import (
    Flask,
    render_template,
    request,
    send_file,
    flash,
    redirect,
    url_for
)

from werkzeug.utils import secure_filename

from crypto_utils import encrypt_file_data, decrypt_file_data


app = Flask(__name__)

# Secure Flask secret key from environment variable
app.secret_key = os.environ.get("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError(
        "FLASK_SECRET_KEY environment variable is not configured."
    )


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Maximum upload size: 20 MB
MAX_FILE_SIZE = 20 * 1024 * 1024

app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/encrypt", methods=["POST"])
def encrypt():

    uploaded_file = request.files.get("file")
    password = request.form.get("password", "")

    if not uploaded_file or not uploaded_file.filename:
        flash("Please select a file.", "error")
        return redirect(url_for("home"))

    filename = secure_filename(uploaded_file.filename)

    if not filename:
        flash("Invalid filename.", "error")
        return redirect(url_for("home"))

    try:
        file_data = uploaded_file.read(MAX_FILE_SIZE + 1)

        if not file_data:
            raise ValueError("The uploaded file is empty.")

        if len(file_data) > MAX_FILE_SIZE:
            raise ValueError("File exceeds the 20 MB limit.")

        encrypted_data = encrypt_file_data(
            file_data,
            password
        )

        return send_file(
            io.BytesIO(encrypted_data),
            as_attachment=True,
            download_name=filename + ".enc",
            mimetype="application/octet-stream"
        )

    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("home"))

    except Exception:
        app.logger.exception("Encryption failed")
        flash("Encryption failed. Please try again.", "error")
        return redirect(url_for("home"))


@app.route("/decrypt", methods=["POST"])
def decrypt():

    uploaded_file = request.files.get("file")
    password = request.form.get("password", "")

    if not uploaded_file or not uploaded_file.filename:
        flash("Please select an encrypted file.", "error")
        return redirect(url_for("home"))

    filename = secure_filename(uploaded_file.filename)

    if not filename:
        flash("Invalid filename.", "error")
        return redirect(url_for("home"))

    try:
        file_data = uploaded_file.read(MAX_FILE_SIZE + 1)

        if not file_data:
            raise ValueError("The uploaded file is empty.")

        if len(file_data) > MAX_FILE_SIZE:
            raise ValueError("File exceeds the 20 MB limit.")

        decrypted_data = decrypt_file_data(
            file_data,
            password
        )

        download_name = (
            filename[:-4]
            if filename.endswith(".enc")
            else filename + ".decrypted"
        )

        return send_file(
            io.BytesIO(decrypted_data),
            as_attachment=True,
            download_name=download_name,
            mimetype="application/octet-stream"
        )

    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("home"))

    except Exception:
        app.logger.exception("Decryption failed")
        flash("Decryption failed. Please try again.", "error")
        return redirect(url_for("home"))


@app.errorhandler(413)
def file_too_large(error):
    flash("File exceeds the 20 MB upload limit.", "error")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=False)
