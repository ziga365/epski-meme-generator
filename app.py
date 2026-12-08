from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
from io import BytesIO
import os
import uuid

app = Flask(__name__)

@app.route("/")
def pozdrav_memelordi():
    return render_template("index.html")

@app.route("/galerija")
def galerija_route():
    return render_template("galerija.html")

@app.route("/generate", methods=["POST"])
def generate():
    uploaded_file = request.files["image"]

    try:
        img = Image.open(uploaded_file)
        img = ImageOps.exif_transpose(img) # stvar je sama obracala slike, oz. jih ni prav obrnala ker se vcasih rotation shrani v metadata
    except Exception:
        return "Error: uploadan file ni veljavna slika.", 400 # 400 je bad request kar je kr kul uporabit

    deepfry_set = request.form.get("deepfry")
    if deepfry_set:
        enhancer = ImageEnhance.Color(img)
        img = enhancer.enhance(3.0)
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(2.0)
        enhancer = ImageEnhance.Sharpness(img)
        img = enhancer.enhance(3.0)

        if img.mode != "RGB": # webp je crashu stvar
            img = img.convert("RGB")

        buffer = BytesIO()
        img.save(buffer, format="JPEG", quality=10)
        buffer.seek(0)
        img = Image.open(buffer)

    draw = ImageDraw.Draw(img)

    font_choice = request.form.get("font", "impact")
    font_files = {
        "impact": "static/fonts/impact.ttf",
        "papyrus": "static/fonts/papyrus.ttf",
        "comic_sans": "static/fonts/comic_sans.ttf",
    }
    


    top_text = request.form.get("top_text", "")
    bottom_text = request.form.get("bottom_text", "")

    if not top_text and not bottom_text:
        if not deepfry_set:
            top_text = "TOP TEXT"
            bottom_text = "BOTTOM TEXT"

    if font_choice == "comic_sans":
        text_size = int(img.height / 8)
        font = ImageFont.truetype(font_files["comic_sans"], text_size)
        outline_color = "red"
        fill_color = "white"

    elif font_choice == "papyrus":
        text_size = int(img.height / 9)
        font = ImageFont.truetype(font_files["papyrus"], text_size)
        outline_color = "black"
        fill_color = "orange";
    
    else:
        text_size = int(img.height / 8)
        font = ImageFont.truetype(font_files["impact"], text_size)
        outline_color = "black"
        fill_color = "white"

    margin = img.height * 0.05
    max_text_width = img.width * 0.9
    temp_text_size = text_size

    if top_text:
        bbox = draw.textbbox((0, 0), top_text, font=font) # bounding box, photoshop trim okol teksta, vrne tuple, [0] x levo, [1] y gor, [2] x desno, [3] y dol
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        size = text_size
        while text_width > max_text_width and size > 10:
            size -= 2
            font = ImageFont.truetype(font_files[font_choice], size)
            bbox = draw.textbbox((0, 0), top_text, font=font)
            text_width = bbox[2] - bbox[0]

        x = (img.width - text_width) / 2
        top_y = margin

        outline_size = max(1, int(size / 15))
        # fake outline, isti tekst mal levo desno gor dol
        if font_choice != "comic_sans":
            draw.text((x-outline_size, top_y-outline_size), top_text, font=font, fill=outline_color)
            draw.text((x+outline_size, top_y-outline_size), top_text, font=font, fill=outline_color)
            draw.text((x-outline_size, top_y+outline_size), top_text, font=font, fill=outline_color)
            draw.text((x+outline_size, top_y+outline_size), top_text, font=font, fill=outline_color)

        draw.text((x, top_y), top_text, font=font, fill=fill_color)
    
    if bottom_text:
        text_size = temp_text_size
        font = ImageFont.truetype(font_files[font_choice], text_size)
        bbox = draw.textbbox((0, 0), bottom_text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        size = text_size
        while text_width > max_text_width and size > 10:
            size -= 2
            font = ImageFont.truetype(font_files[font_choice], size)
            bbox = draw.textbbox((0, 0), bottom_text, font=font)
            text_width = bbox[2] - bbox[0]

        x = (img.width - text_width) / 2
        bottom_y = img.height - (text_height * 1.2) - margin

        outline_size = max(1, int(size / 15))
        # fake outline, isti tekst mal levo desno gor dol
        if font_choice != "comic_sans":
            draw.text((x-outline_size, bottom_y-outline_size), bottom_text, font=font, fill=outline_color)
            draw.text((x+outline_size, bottom_y-outline_size), bottom_text, font=font, fill=outline_color)
            draw.text((x-outline_size, bottom_y+outline_size), bottom_text, font=font, fill=outline_color)
            draw.text((x+outline_size, bottom_y+outline_size), bottom_text, font=font, fill=outline_color)

        draw.text((x, bottom_y), bottom_text, font=font, fill=fill_color)

    img.save("static/epic_jazjaz.png")

    return render_template("result.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001)) # dobi port kot environment variable kar je definirano v dockerfajlu
    app.run(host="0.0.0.0", port=port, debug=True)