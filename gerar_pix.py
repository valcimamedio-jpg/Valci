"""Gera um QR Code Pix estático (padrão BR Code do Banco Central).

Uso:
    pip install "qrcode[pil]"
    python3 gerar_pix.py                  # Nubank (celular), sem valor
    python3 gerar_pix.py sicredi          # Sicredi (chave aleatória), sem valor
    python3 gerar_pix.py sicredi 25.90    # Sicredi com valor fixo de R$ 25,90
"""
import os
import sys
import unicodedata

import qrcode
from PIL import Image, ImageChops, ImageDraw, ImageFont

# ---- Configuração ----------------------------------------------------------
PERFIS = {
    "nubank": {
        "chave": "+5595981297185",             # chave do tipo telefone
        "chave_texto": ["Chave (celular): (95) 98129-7185"],
        "nome": "ANA CLARA ALVARENGA STRAPAZZON",  # aparece na imagem
        "nome_pix": "ANA CLARA A STRAPAZZON",      # dentro do QR Code (máx. 25)
        "banco": "Nubank", "cor_banco": "#820AD1",
        "arquivo": "pix_qrcode",
    },
    "sicredi": {
        "chave": "a6f31973-cc61-4394-bd5e-2c2c60b97e19",  # chave aleatória
        "chave_texto": ["Chave aleatória:", "a6f31973-cc61-4394-bd5e-2c2c60b97e19"],
        "nome": "VM STRAPAZZON REPRESENTAÇÕES",
        "nome_pix": "VM STRAPAZZON REPRES",
        "banco": "Sicredi", "cor_banco": "#3FA110",
        "arquivo": "pix_qrcode_sicredi",
    },
}
CIDADE = "BOA VISTA"           # até 15 caracteres
LOGO = "logo_vmcar.png"       # logomarca clarinha no fundo
OPACIDADE_LOGO = 0.20         # 0 = invisível, 1 = forte (acima de ~0.3 pode atrapalhar a leitura)
TXID = "***"                   # "***" = sem identificador específico
# ---------------------------------------------------------------------------


def _limpa(texto, limite):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return texto.upper()[:limite]


def _campo(id_, valor):
    return f"{id_}{len(valor):02d}{valor}"


def _crc16(payload):
    crc = 0xFFFF
    for byte in payload.encode():
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) if crc & 0x8000 else (crc << 1)
            crc &= 0xFFFF
    return f"{crc:04X}"


def gerar_payload(perfil, valor=None):
    conta = _campo("00", "br.gov.bcb.pix") + _campo("01", perfil["chave"])
    payload = (
        _campo("00", "01")
        + _campo("26", conta)
        + _campo("52", "0000")
        + _campo("53", "986")
        + (_campo("54", f"{valor:.2f}") if valor else "")
        + _campo("58", "BR")
        + _campo("59", _limpa(perfil["nome_pix"], 25))
        + _campo("60", _limpa(CIDADE, 15))
        + _campo("62", _campo("05", TXID))
        + "6304"
    )
    return payload + _crc16(payload)


def gerar_imagem(perfil, payload, arquivo, valor=None):
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,
                       box_size=12, border=4)
    qr.add_data(payload)
    qr.make(fit=True)
    img_qr = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    w, h = img_qr.size
    linhas = ([(t, "black") for t in perfil["chave_texto"]]
              + [(perfil["nome"], "#555555"),
                 (f"Banco: {perfil['banco']}", perfil["cor_banco"])])
    topo, rodape = 90, 40 + 32 * len(linhas) + 15
    img = Image.new("RGB", (w, h + topo + rodape), "white")
    img.paste(img_qr, (0, topo))
    d = ImageDraw.Draw(img)
    try:
        grande = ImageFont.truetype("DejaVuSans-Bold.ttf", 40)
        pequena = ImageFont.truetype("DejaVuSans.ttf", 24)
    except OSError:
        grande = pequena = ImageFont.load_default()

    def centro(y, texto, fonte, cor="black"):
        largura = d.textlength(texto, font=fonte)
        d.text(((w - largura) / 2, y), texto, font=fonte, fill=cor)

    centro(30, "Pague com Pix", grande, "#32BCAD")
    linha = f"Valor: R$ {valor:.2f}".replace(".", ",") if valor else "Escaneie e digite o valor"
    centro(topo + h + 5, linha, pequena)
    for i, (texto, cor) in enumerate(linhas):
        centro(topo + h + 40 + 32 * i, texto, pequena, cor)
    if LOGO and os.path.exists(LOGO):
        img = _aplica_logo(img, topo)
    img.save(arquivo)


def _aplica_logo(img, topo=90):
    """Coloca a logomarca bem clarinha no fundo, atrás do QR Code (marca d'água)."""
    w, h = img.size
    logo = Image.open(LOGO).convert("RGB").resize((w, w), Image.LANCZOS)
    escuro = Image.new("RGB", (w, h), "black")   # fundo da logomarca é preto
    escuro.paste(logo, (0, topo))
    fundo = Image.blend(Image.new("RGB", (w, h), "white"), escuro, OPACIDADE_LOGO)
    return ImageChops.multiply(img, fundo)


if __name__ == "__main__":
    args = sys.argv[1:]
    nome_perfil = args.pop(0).lower() if args and args[0].lower() in PERFIS else "nubank"
    perfil = PERFIS[nome_perfil]
    valor = float(args[0].replace(",", ".")) if args else None
    payload = gerar_payload(perfil, valor)
    base = perfil["arquivo"]
    arquivo = f"{base}_{valor:.2f}.png".replace(".", "_", 1) if valor else f"{base}.png"
    gerar_imagem(perfil, payload, arquivo, valor)
    print("Pix Copia e Cola:")
    print(payload)
    print(f"\nImagem salva em: {arquivo}")
