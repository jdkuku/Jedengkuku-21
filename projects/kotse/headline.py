# this film's thumbnail headlines, run by ../bote/thumb.py; the picture is 1920 x 1080. THUMB picks one: bakal (frame 0), ligtas (frames 1 + 2), buhay (3), takbo (4). words(text, size, x, y, fill, ink, outline, tilt)
Y, WH_, INK = '#ffe11f', '#ffffff', '#1a1210'; T = os.environ.get('THUMB', 'bakal')
if T == 'bakal': words("'YAN!", 270, 1440, 166, WH_, INK, 21, 2); words('BAKAL', 282, 508, 196, Y, INK, 21, 2)
if T == 'ligtas':  # two pictures side by side, a stroke of lightning between them
    from PIL import ImageChops
    B = Image.open(sys.argv[1].replace('0001', '0002')).convert('RGB'); s = im.width / 1920; Z = [(1010, -40), (930, 190), (1010, 250), (915, 520), (1000, 590), (905, 860), (965, 910), (900, 1130)]; ox = 460  # how far each picture moves to the side
    L0, R0 = Image.new('RGB', im.size), Image.new('RGB', im.size); L0.paste(im, (int(-ox * s), 0)); R0.paste(B, (int(ox * s), 0)); P = [(x * s, y * s) for x, y in Z]; m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(P + [(im.width, 1130 * s), (im.width, -40)], fill=255); im = Image.composite(R0, L0, m)
    for w, bl, c in ((95, 34, (70, 110, 255)), (46, 12, (140, 170, 255)), (20, 1.2, (255, 255, 255))): g = Image.new('L', im.size, 0); d = ImageDraw.Draw(g); d.line(P, fill=255, width=int(w * s), joint='curve'); g = g.filter(ImageFilter.GaussianBlur(bl * s)); im = ImageChops.screen(im, Image.merge('RGB', [g.point(lambda v, k=k: int(v * k / 255)) for k in c]))
    words('LIGTAS?', 214, 1440, 160, Y, INK, 20, 2); words('SINO ANG', 194, 486, 186, WH_, INK, 20, 2)
if T == 'buhay': words('TAYO?!', 224, 1470, 150, WH_, INK, 20, 2); words('BUHAY PA', 202, 506, 184, Y, INK, 20, 2)
if T == 'takbo': words('NA!', 292, 1506, 152, WH_, INK, 22, 2); words('TAKBO', 292, 778, 178, Y, INK, 22, 2)
