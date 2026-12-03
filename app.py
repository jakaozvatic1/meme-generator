
from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont
import io
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        image_file = request.files["image"]
        top_text = request.form["top_text"]
        bottom_text = request.form["bottom_text"]

        image = Image.open(image_file).convert("RGB")
        draw = ImageDraw.Draw(image)

        try:
            font = ImageFont.truetype("arial.ttf", 50)
        except OSError:
            font = ImageFont.load_default()

        def draw_text(text, y):
            if not text:
                return

            x = image.width // 2
            draw.text(
                (x, y),
                text.upper(),
                font=font,
                fill="white",
                stroke_width=3,
                stroke_fill="black",
                anchor="mm"
            )

        draw_text(top_text, 40)
        draw_text(bottom_text, image.height - 40)

        output = io.BytesIO()
        image.save(output, format="PNG")
        output.seek(0)

        return send_file(
            output,
            mimetype="image/png",
            as_attachment=False,
            download_name="meme.png"
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
