import tkinter as tk
from tkinter import filedialog, Toplevel, Label
from PIL import Image, ImageDraw, ImageSequence, ImageFilter, ImageTk
import cv2
import os
import ffmpeg
import base64
from io import BytesIO

video_selecionado = None

# Desculpe o base64 no meio do codigo :) ,mas não quero colocar em um arquivo externo.
IMAGEM_BASE64 = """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"""

def extrair_audio(video_path, output_folder="sprites"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    audio_output = os.path.join(output_folder, os.path.splitext(os.path.basename(video_path))[0] + ".wav")
    try:
        ffmpeg.input(video_path).output(audio_output, format="wav").run(overwrite_output=True)
        print(f"Áudio extraído e salvo em: {audio_output}")
    except Exception as e:
        print(f"Erro ao extrair áudio: {e}")

def aplicar_zoom_imagem(img, zoom_factor):
    if zoom_factor <= 1:
        return img
    largura, altura = img.size
    new_w = int(largura / zoom_factor)
    new_h = int(altura / zoom_factor)
    left = (largura - new_w) // 2
    top = (altura - new_h) // 2
    right = left + new_w
    bottom = top + new_h
    img_cortada = img.crop((left, top, right, bottom))
    img_zoom = img_cortada.resize((largura, altura), Image.LANCZOS)
    return img_zoom

def criar_tabuleiro_xadrez(video_path=None, suavizar=False, lado_quadrado=128, quadrados=8, aplicar_nitidez=False, zoom_textura=1.0):
    tamanho = lado_quadrado * quadrados
    cores = [(220, 220, 220), (100, 100, 100)]

    if video_path:
        frames = []
        if video_path.lower().endswith(('.mp4', '.avi', '.mov')):
            cap = cv2.VideoCapture(video_path)
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                interp = cv2.INTER_LINEAR if suavizar else cv2.INTER_NEAREST
                frame_resized = cv2.resize(frame, (lado_quadrado, lado_quadrado), interpolation=interp)
                pil_frame = Image.fromarray(cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB))
                pil_frame = aplicar_zoom_imagem(pil_frame, zoom_textura)
                if aplicar_nitidez:
                    pil_frame = pil_frame.filter(ImageFilter.SHARPEN)
                frames.append(pil_frame)
            cap.release()
        elif video_path.lower().endswith('.gif'):
            gif = Image.open(video_path)
            for frame in ImageSequence.Iterator(gif):
                interp = Image.BILINEAR if suavizar else Image.NEAREST
                pil_frame = frame.resize((lado_quadrado, lado_quadrado), interp).convert("RGB")
                pil_frame = aplicar_zoom_imagem(pil_frame, zoom_textura)
                if aplicar_nitidez:
                    pil_frame = pil_frame.filter(ImageFilter.SHARPEN)
                frames.append(pil_frame)
        else:
            print("Formato de arquivo não suportado.")
            return

        total_quadrados = quadrados * quadrados
        num_tabuleiros = len(frames) // total_quadrados + (1 if len(frames) % total_quadrados != 0 else 0)

        os.makedirs("sprites", exist_ok=True)

        for tabuleiro_num in range(num_tabuleiros):
            img = Image.new("RGB", (tamanho, tamanho), "white")
            draw = ImageDraw.Draw(img)

            for i in range(quadrados):
                for j in range(quadrados):
                    cor = cores[(i + j) % 2]
                    x0, y0 = j * lado_quadrado, i * lado_quadrado
                    x1, y1 = x0 + lado_quadrado, y0 + lado_quadrado
                    draw.rectangle([x0, y0, x1, y1], fill=cor)

                    idx = tabuleiro_num * total_quadrados + i * quadrados + j
                    if idx < len(frames):
                        img.paste(frames[idx], (x0, y0))
                    else:
                        img.paste(frames[-1], (x0, y0))

            img.save(f"sprites/tabuleiro_xadrez_com_video_{tabuleiro_num + 1}.png")

        print(f"{num_tabuleiros} sprites criados com sucesso na pasta 'sprites'!")
        if video_path.lower().endswith(('.mp4', '.avi', '.mov')):
            extrair_audio(video_path)
    else:
        print("Nenhum arquivo carregado.")

def gerar_texte():
    if not video_selecionado:
        print("Nenhum vídeo selecionado.")
        return

    lado = int(entry_tamanho.get())
    suavizar = var_suavizar.get()
    nitidez = var_nitidez.get()
    zoom = float(entry_zoom.get())

    frame = None
    if video_selecionado.lower().endswith(('.mp4', '.avi', '.mov')):
        cap = cv2.VideoCapture(video_selecionado)
        ret, frame_cv = cap.read()
        cap.release()
        if not ret:
            print("Não foi possível ler o frame do vídeo.")
            return
        frame_original = cv2.resize(frame_cv, (lado, lado), interpolation=cv2.INTER_NEAREST)
        frame_original = Image.fromarray(cv2.cvtColor(frame_original, cv2.COLOR_BGR2RGB))

        interp = cv2.INTER_LINEAR if suavizar else cv2.INTER_NEAREST
        frame_cv_efeitos = cv2.resize(frame_cv, (lado, lado), interpolation=interp)
        frame_efeitos = Image.fromarray(cv2.cvtColor(frame_cv_efeitos, cv2.COLOR_BGR2RGB))

    elif video_selecionado.lower().endswith('.gif'):
        gif = Image.open(video_selecionado)
        frame_original = gif.convert("RGB").resize((lado, lado), Image.NEAREST)
        frame_efeitos = gif.convert("RGB").resize((lado, lado), Image.BILINEAR if suavizar else Image.NEAREST)
    else:
        print("Formato de arquivo não suportado.")
        return

    frame_original.save("sprites/texte_original.png")
    frame_efeitos = aplicar_zoom_imagem(frame_efeitos, zoom)
    if nitidez:
        frame_efeitos = frame_efeitos.filter(ImageFilter.SHARPEN)
    frame_efeitos.save("sprites/texte_com_efeitos.png")

    print("Imagens 'texte_original.png' e 'texte_com_efeitos.png' geradas na pasta 'sprites'.")

def abrir_video():
    global video_selecionado
    video_path = filedialog.askopenfilename(filetypes=[("Vídeo ou GIF", "*.mp4 *.avi *.mov *.gif")])
    if video_path:
        video_selecionado = video_path
        label_video.config(text=f"Arquivo selecionado: {os.path.basename(video_path)}")

def gerar_sprites():
    if not video_selecionado:
        print("Nenhum vídeo selecionado.")
        return
    try:
        lado = int(entry_tamanho.get())
        qnt = int(entry_quadrados.get())
        zoom = float(entry_zoom.get())
    except ValueError:
        print("Valores inválidos.")
        return
    suavizar = var_suavizar.get()
    nitidez = var_nitidez.get()
    criar_tabuleiro_xadrez(video_path=video_selecionado, suavizar=suavizar, lado_quadrado=lado,
                          quadrados=qnt, aplicar_nitidez=nitidez, zoom_textura=zoom)

def atualizar_previa(*args):
    try:
        lado = int(entry_tamanho.get())
        qnt = int(entry_quadrados.get())
        total = lado * qnt
        label_previa.config(text=f"Tamanho da imagem: {total}x{total} px ({qnt}x{qnt} quadrados)")
    except ValueError:
        label_previa.config(text="Valores inválidos")

def mostrar_tooltip(event):
    global tooltip_window
    tooltip_window = Toplevel(root)
    tooltip_window.wm_overrideredirect(True)
    tooltip_window.geometry(f"+{event.x_root + 20}+{event.y_root}")

    img_data = base64.b64decode(IMAGEM_BASE64)
    img = Image.open(BytesIO(img_data))
    img = img.resize((180, 96), Image.NEAREST)
    tk_img = ImageTk.PhotoImage(img)
    label = Label(tooltip_window, image=tk_img)
    label.image = tk_img
    label.pack()

def esconder_tooltip(event):
    if tooltip_window:
        tooltip_window.destroy()

root = tk.Tk()
root.title("Video2TapeBeta")

tk.Label(root, text="Tamanho de cada quadrado (px):").pack()
entry_tamanho = tk.Entry(root)
entry_tamanho.insert(0, "128")
entry_tamanho.pack()
entry_tamanho.bind("<KeyRelease>", atualizar_previa)

tk.Label(root, text="Número de quadrados por linha/coluna:").pack()
entry_quadrados = tk.Entry(root)
entry_quadrados.insert(0, "8")
entry_quadrados.pack()
entry_quadrados.bind("<KeyRelease>", atualizar_previa)

label_previa = tk.Label(root, text="")
label_previa.pack(pady=5)
atualizar_previa()

frame_suavizacao = tk.Frame(root)
frame_suavizacao.pack(pady=10)

var_suavizar = tk.BooleanVar(value=False)
check_suavizar = tk.Checkbutton(frame_suavizacao, text="Aplicar filtro de suavização", variable=var_suavizar)
check_suavizar.pack(side="left")

label_help = tk.Label(frame_suavizacao, text="(?)", fg="blue", cursor="question_arrow")
label_help.pack(side="left", padx=5)
label_help.bind("<Enter>", mostrar_tooltip)
label_help.bind("<Leave>", esconder_tooltip)

var_nitidez = tk.BooleanVar(value=False)
check_nitidez = tk.Checkbutton(root, text="Aplicar nitidez (melhorar qualidade)", variable=var_nitidez)
check_nitidez.pack(pady=5)

tk.Label(root, text="Zoom da textura (1.0 = sem zoom):").pack()
entry_zoom = tk.Entry(root)
entry_zoom.insert(0, "1.0")
entry_zoom.pack()

btn_abrir_video = tk.Button(root, text="Abrir Vídeo ou GIF", command=abrir_video)
btn_abrir_video.pack(pady=10)

label_video = tk.Label(root, text="Nenhum vídeo selecionado")
label_video.pack(pady=5)

btn_gerar = tk.Button(root, text="Gerar", command=gerar_sprites)
btn_gerar.pack(pady=10)

btn_gerar_texte = tk.Button(root, text="Gerar Texte", command=gerar_texte)
btn_gerar_texte.pack(pady=10)

root.mainloop()
