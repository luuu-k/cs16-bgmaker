
from PIL import Image
from pathlib import Path
import sys

if len(sys.argv) < 2:
    print("Uso: py dividir_bg.py imagem.png")
    raise SystemExit(1)

entrada = Path(sys.argv[1])
saida = Path("BG_CS16")

img = Image.open(entrada).convert("RGB")
largura, altura = img.size

saida.mkdir(exist_ok=True)
pasta = saida / "resource" / "background"
pasta.mkdir(parents=True, exist_ok=True)

linhas = []

linhas.append(f"resolution {largura} {altura}")

for y in range(0, altura, 256):
    for x in range(0, largura, 256):
        coluna = "abcd"[x // 256]
        linha = y // 256 + 1

        nome = f"800_{linha}_{coluna}_loading.tga"

        tile = img.crop((
            x, y,
            min(x + 256, largura),
            min(y + 256, altura)
        ))

        tile.save(pasta / nome, format="TGA")

        linhas.append(
            f"resource/background/{nome}\tscaled\t{x}\t{y}"
        )

layout = "\n".join(linhas) + "\n"

resource = saida / "resource"
(resource / "BackgroundLayout.txt").write_text(
    layout, encoding="ascii"
)
(resource / "BackgroundLoadingLayout.txt").write_text(
    layout, encoding="ascii"
)

print(f"Concluído! Imagem: {largura}x{altura}")
print(f"Arquivos gerados em: {saida.resolve()}")
