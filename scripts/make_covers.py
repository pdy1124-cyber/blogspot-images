#!/usr/bin/env python3
"""11-27 블로그 표지(banner) + 본문 인포그래픽 생성 — 기존 11-26 표지와 동일한 스타일."""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont

FONT_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
OUT = "covers/2026-11-27"

DARK = (61, 70, 111)
DARK2 = (61, 73, 113)
BG_B = (78, 90, 130)
CIRCLE = (136, 155, 195)
CIRCLE2 = (92, 106, 146)
BODY_BG = (246, 247, 251)
RULE = (112, 130, 170)
WHITE = (255, 255, 255)


def font(size):
    return ImageFont.truetype(FONT_R, size)


def bold_text(draw, xy, text, f, fill=WHITE, stroke=2, anchor="la"):
    draw.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=fill, anchor=anchor)


def wrap(text, f, max_w, draw):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap_any(text, f, max_w, draw):
    """공백이 없는 긴 문자열도 글자 단위로 잘라 줄바꿈."""
    lines = []
    paras = []
    for chunk in text.split("\n"):
        paras.extend(wrap(chunk, f, max_w, draw))
    for para in paras:
        if draw.textlength(para, font=f) <= max_w:
            lines.append(para)
            continue
        cur = ""
        for ch in para:
            if draw.textlength(cur + ch, font=f) <= max_w:
                cur += ch
            else:
                lines.append(cur)
                cur = ch
        if cur:
            lines.append(cur)
    return lines


def gradient(w, h, top, bottom):
    im = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return im


def banner(headline, source, path, size=92):
    W, H = 1920, 1080
    im = gradient(W, H, DARK2, BG_B)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.ellipse([1620 - 430, 140 - 430, 1620 + 430, 140 + 430], fill=CIRCLE + (255,))
    od.ellipse([-120 - 300, 1180 - 300, -120 + 300, 1180 + 300], fill=CIRCLE2 + (130,))
    od.ellipse([1620 - 430, 140 - 430, 1620 + 430, 140 + 430], fill=CIRCLE + (255,))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im)

    # 왼쪽 세로 흰색 바
    d.rectangle([122, 250, 132, 830], fill=(254, 255, 253))

    f = font(size)
    lines = wrap_any(headline, f, 1450, d)
    lh = int(size * 1.28)
    total = lh * len(lines)
    y = (H - total) // 2 - 40
    for ln in lines:
        bold_text(d, (192, y), ln, f, stroke=3)
        y += lh

    fs = font(30)
    d.text((192, 985), source, font=fs, fill=(228, 232, 242))
    im.save(path, quality=92)
    print("saved", path, im.size)


def infographic(hdr, bullets, source, path):
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), BODY_BG)
    d = ImageDraw.Draw(im)

    # 헤더
    hf = font(62)
    hlines = wrap_any(hdr, hf, W - 130, d)
    hlh = int(62 * 1.3)
    hdr_h = max(380, 110 + hlh * len(hlines))
    d.rectangle([0, 0, W, hdr_h], fill=DARK)
    y = (hdr_h - hlh * len(hlines)) // 2
    for ln in hlines:
        bold_text(d, (65, y), ln, hf, stroke=2)
        y += hlh
    d.rectangle([0, hdr_h, W, hdr_h + 6], fill=RULE)

    # 카드 본문 자동 맞춤
    top = hdr_h + 55
    bottom = H - 130
    for tsize in (38, 36, 34, 32, 30, 28):
        tf = font(tsize)
        numf = font(int(tsize * 0.95))
        pad = 42
        text_w = W - 100 - 150 - pad
        blocks = []
        lh = int(tsize * 1.42)
        for b in bullets:
            lines = wrap_any(b, tf, text_w, d)
            h = max(2 * 36 + 40, lh * len(lines) + 2 * pad)
            blocks.append((lines, h))
        gap = 26
        total = sum(h for _, h in blocks) + gap * (len(blocks) - 1)
        if total <= bottom - top:
            break

    y = top + max(0, (bottom - top - total) // 2)
    for i, (lines, h) in enumerate(blocks, 1):
        d.rounded_rectangle([50, y, W - 50, y + h], radius=30, fill=WHITE, outline=(220, 225, 236), width=2)
        cx, cy = 50 + 55, y + h // 2
        d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=DARK)
        nw = d.textlength(str(i), font=numf)
        d.text((cx - nw / 2, cy - tsize * 0.72), str(i), font=numf, fill=WHITE,
               stroke_width=1, stroke_fill=WHITE)
        ty = y + (h - lh * len(lines)) // 2
        for ln in lines:
            d.text((50 + 150, ty), ln, font=tf, fill=(29, 35, 49))
            ty += lh
        y += h + gap

    # 출처
    sf = font(22)
    slines = wrap_any(source, sf, W - 130, d)
    sy = H - 40 - len(slines) * 30
    for ln in slines:
        d.text((65, sy), ln, font=sf, fill=(110, 118, 140))
        sy += 30

    im.save(path, quality=92)
    print("saved", path, im.size)


POSTS = [
    dict(
        slot="07",
        hdr="유류세 인하 2개월 연장\n휘발유 122원·경유 145원 유지",
        banner_line="12월부터 유류세 인하 2개월 연장\n휘발유 122원·경유 145원 유지",
        bullets=[
            "기간: 2026년 12월 1일부터 2027년 1월 31일까지입니다.",
            "인하율: 휘발유 15%, 경유 25%, 부탄 25%로 지금과 같습니다.",
            "리터당 인하액(부가세 포함): 휘발유 122원, 경유 145원, 부탄 51원입니다.",
            "인하 후 세율: 휘발유 698원, 경유 436원, 부탄 152원입니다.",
            "이번 결정은 기존 인하율 유지입니다. 세금이 추가로 더 내려가지는 않습니다.",
        ],
        src="출처: 재정경제부·정책브리핑(2026-11-11) · 세금 기준 금액이며 주유소 판매가격은 다를 수 있습니다",
    ),
    dict(
        slot="12",
        hdr="국민비서 알림 19종 추가\n무료 신청 방법",
        banner_line="국민비서 알림 19종 추가\n무료로 신청하는 방법",
        bullets=[
            "새로 늘어난 알림: 19종입니다. 생활안전, 복지·문화, 생활밀착형 정보, 경제활동 분야입니다.",
            "이용 방법: 국민비서 누리집(www.ips.go.kr)이나 카카오톡, 네이버앱, 토스, 금융기관 앱 등 21개 모바일 앱에서 신청합니다. 무료입니다.",
            "새 이용 채널: NH pay, NH콕뱅크, 삼성카드 모니모 3곳이 추가됐습니다.",
            "이벤트: 11월 25일부터 12월 13일까지 새 알림을 신청한 사람 중 1,000명을 추첨해 모바일 기프티콘을 줍니다.",
        ],
        src="출처: 행정안전부 보도자료(2026-11-25) · 정책브리핑 전재본",
    ),
    dict(
        slot="18",
        hdr="갑자기 생계가 막막해졌다면\n긴급복지지원 요청 방법",
        banner_line="갑자기 생계가 막막해졌다면\n긴급복지지원 요청 방법",
        bullets=[
            "무엇인가: 갑작스러운 위기로 생계가 어려워진 저소득 가구에 생계·의료·주거 등을 빠르게 지원하는 제도입니다.",
            "요청 방법: 행정복지센터 방문 또는 국번 없이 129 전화입니다.",
            "대신 알릴 수 있나: 본인뿐 아니라 가족과 이웃도 위기상황을 신고할 수 있습니다.",
            "절차: 현장확인을 거쳐 지원하고, 소득·재산 기준은 지원 후 조사와 적정성 심사에서 판단합니다.",
        ],
        src="출처: 보건복지부 긴급복지지원 안내 · 보건복지상담센터 129",
    ),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for p in POSTS:
        banner(p["banner_line"], p["src"].split(" · ")[0], f"{OUT}/2026-11-27_blog{p['slot']}-banner.jpg")
        infographic(p["hdr"], p["bullets"], p["src"], f"{OUT}/2026-11-27_blog{p['slot']}-infographic.jpg")
