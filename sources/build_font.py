"""Stambh: monoline condensed letters, first measured from the CHRISTMAS lettering.
Skeleton units: baseline 0, cap height 1000, y up. Run: python build_font.py          -> Stambh (with lowercase)
     python build_font.py --caps   -> Stambh Caps (all capitals)
     add --bold to either for the bold weight
Needs: fonttools brotli skia-pathops"""
import os, sys, unicodedata
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

CAPS, BOLD = "--caps" in sys.argv, "--bold" in sys.argv
NAME, VERSION = ("Stambh Caps" if CAPS else "Stambh"), "1.600"
STYLE = "Bold" if BOLD else "Regular"
COPYRIGHT = "Copyright 2026 The Stambh Project Authors (https://github.com/dhiraj1014/stambh)"
LICENSE = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
           "This license is available with a FAQ at: https://openfontlicense.org")
UPM, K = 2000, 1.4            # K: skeleton -> font units
SW = 84 if BOLD else 48       # stroke width
T, B, M = 1000-SW/2, SW/2, 1000/3   # centre lines: top, bottom, waist (1/3 = 2:1 upper:lower)
HI, LOW = M+85, M-85          # open stroke ends just above / below the waist
A, W = 120, 130               # arch height, skeleton width before widening (see WIDEN)
SB = 40                       # side bearing outside the stroke
q = .6                        # arch squareness

def topL(x0, x1, y=T, a=A):   # (x0,y-a) up to (x1,y)
    return f"C{x0},{y-a+q*a} {x1-q*(x1-x0)},{y} {x1},{y}"
def topR(x0, x1, y=T, a=A):   # (x0,y) down to (x1,y-a)
    return f"C{x0+q*(x1-x0)},{y} {x1},{y-a+q*a} {x1},{y-a}"
def arch(x0, x1, y=T, a=A):
    m = (x0+x1)/2; return topL(x0, m, y, a)+topR(m, x1, y, a)
def bowl(x0, x1, y=B, a=A):   # bottom arch from (x0,y+a) to (x1,y+a)
    return arch(x0, x1, y, -a)
def oval(x0, x1, y0, y1, a=A):
    return f"M{x0},{y0+a}V{y1-a}{arch(x0,x1,y1,a)}V{y0+a}{bowl(x1,x0,y0,a)}Z"
DOT = 56 if BOLD else 32
def dot(x, y, r=DOT):
    k = r*.5523
    return ("dot", f"M{x-r},{y}C{x-r},{y+k} {x-k},{y+r} {x},{y+r}C{x+k},{y+r} {x+r},{y+k} {x+r},{y}"
                   f"C{x+r},{y-k} {x+k},{y-r} {x},{y-r}C{x-k},{y-r} {x-r},{y-k} {x-r},{y}Z", x)

G = {}   # name -> (skeleton strokes, skeleton width, lsb, rsb)
def g(name, strokes, w=W, l=SB, r=None):
    G[name] = ([strokes] if isinstance(strokes, str) else list(strokes), w, l, l if r is None else r)

STEM = f"M0,{B}V{T}"
RB = f"V{M+225}C{W},{M+85} 105,{M} 40,{M}H0"           # R's long bowl closing on the waist
SHO = f"M62,{M}C108,{M} {W},{M-40} {W},{M-95}"       # shoulder leaving the waist
LEG = SHO+f"V{B}"
def spine(y, end):            # S-curve whose middle sits on height y
    return f"V{y+155}C0,{y+62} 34,{y+22} 65,{y}C96,{y-22} {W},{y-40} {W},{end}"
SPINE = spine(M, M-95)+f"V{B+A}"   # centred on the shared waist
LO = M-A                  # where the short lower bowls turn
CB = 148

# ---- capitals (C H R I S T M A are traced from the photo)
g("A", [f"M0,{B}V{T-A}{arch(0,W)}V{B}", f"M0,{M}H{W}"])
g("B", [f"M0,{M}V{T}H50{topR(50,W)}{RB}", f"M0,{M}V{B}H45", f"{SHO}V{B+A}{topL(W,45,B,-A)}"])
g("C", f"M{CB},{HI}V{T-A}{arch(CB,0)}V{B+A}{bowl(0,CB-4)}V{LOW}", CB, SB, 32)
g("D", f"M0,{B}V{T}H45{topR(45,W)}V{B+A}{topL(W,45,B,-A)}Z")
g("E", [f"M100,{T}H0V{B}H100", f"M0,{M}H84"], 100, SB, 18)
g("F", [f"M100,{T}H0V{B}", f"M0,{M}H84"], 100, SB, 14)
g("G", f"M{W+6},560V{T-A}{arch(W+6,0)}V{B+A}{bowl(0,W+6)}V{M}H76", W+6)
g("H", [STEM, f"M{W},{B}V{T}", f"M0,{M}H{W}"])
g("I", STEM, 0)
g("J", f"M112,{T}V{B+A}{bowl(112,0)}V{LOW}", 112)
g("K", [STEM, f"M{W},{T}{RB}", LEG])
g("L", f"M0,{T}V{B}H100", 100, SB, 14)
g("M", [f"M0,{B}V{T}L88,{M}L176,{T}V{B}"], 176)
g("N", f"M0,{B}V{T}L{W+12},{B}V{T}", W+12)
g("O", oval(0,W,B,T))
g("P", [f"M0,{B}V{T}H50{topR(50,W)}{RB}"], W, SB, 26)
g("Q", [oval(0,W,B,T), f"M66,{M}L{W+18},-34"], W, SB, 30)
g("R", [f"M0,{B}V{T}H50{topR(50,W)}{RB}", LEG])
g("S", f"M{W},{HI}V{T-A}{arch(W,0)}{SPINE}{bowl(W,0)}V{LOW}")
g("T", [f"M0,{T}H92", f"M46,{T}V{B}"], 92, 13)
g("U", f"M0,{T}V{B+A}{bowl(0,W)}V{T}")
g("V", f"M0,{T}L74,{B}L148,{T}", 148, 16)
g("W", [f"M0,{T}V{B+A}{bowl(0,100)}V{M}", f"M100,{B+A}{bowl(100,200)}V{T}"], 200)
g("X", [f"M0,{T}L70,{M}L0,{B}", f"M140,{T}L70,{M}L140,{B}"], 140, 20)
g("Y", [f"M0,{T}V{M+225}C0,{M+85} 22,{M} 70,{M}C118,{M} 140,{M+85} 140,{M+225}V{T}", f"M70,{M}V{B}"], 140, 28)
g("Z", f"M0,{T}H120L0,{B}H120", 120, 18)

# ---- figures (tabular)
g("zero", oval(0,W,B,T))
g("one", f"M0,{T-100}L62,{T}V{B}", 62, 90, 90)
g("two", f"M0,700V{T-A}{arch(0,W)}V{M+200}C{W},{M+4} 0,{M+4} 0,60V{B}H{W}")
g("three", [f"M0,700V{T-A}{arch(0,W)}{RB[:-1]}50", f"{SHO}V{B+A}{bowl(W,0)}V{LOW}"])
g("four", [f"M0,{T}V{M}H{W}", f"M{W},560V{B}"])
g("five", f"M{W},{T}H0{SPINE}{bowl(W,0)}V{LOW}")
g("six", f"M{W},700V{T-A}{arch(W,0)}V{B+A}{bowl(0,W)}V{LO}{arch(W,0,M)}")
g("seven", f"M0,{T}H{W}V860C{W},600 36,420 36,{B}")
g("eight", [oval(0,W,M,T), oval(0,W,B,M)])
g("nine", [oval(0,W,M,T), f"M{W},{T-A}V{B+A}{bowl(W,0)}V{LOW}"])

# ---- punctuation and symbols
g("space", [], 0, 85)
D = DOT
g("period", [dot(0,D)], 0, 34); g("periodcentered", [dot(0,500)], 0, 34)
g("bullet", [dot(0,500,58)], 0, 60)
g("colon", [dot(0,D), dot(0,400)], 0, 34)
g("comma", [dot(0,D), "M8,30C8,-20 -4,-50 -24,-74"], 0, 36)
g("semicolon", [dot(0,D), dot(0,400), "M8,30C8,-20 -4,-50 -24,-74"], 0, 36)
g("ellipsis", [dot(0,D), dot(110,D), dot(220,D)], 220, 34)
g("exclam", [f"M0,{T}V{M}", dot(0,D)], 0, 34)
g("exclamdown", [f"M0,24V{1000-M}", dot(0,968)], 0, 34)
g("question", [f"M0,700V{T-A}{arch(0,W)}V{M+330}C{W},{M+180} 65,{M+190} 65,{M+70}V{M}", dot(65,D)])
g("questiondown", [f"M{W},300V{B+A}{bowl(W,0)}V{670-M}C0,{820-M} 65,{810-M} 65,{930-M}V{1000-M}", dot(65,968)])
g("quotesingle", f"M0,{T}V800", 0, 28); g("quotedbl", [f"M0,{T}V800", f"M84,{T}V800"], 84, 28)
def q9(x, y): return [dot(x,y), f"M{x+8},{y}C{x+8},{y-50} {x-4},{y-80} {x-24},{y-104}"]
def q6(x, y): return [dot(x,y-104), f"M{x-8},{y-104}C{x-8},{y-54} {x+4},{y-24} {x+24},{y}"]
g("quoteright", q9(0,960), 0, 34); g("quoteleft", q6(0,970), 0, 34)
g("quotedblright", q9(0,960)+q9(94,960), 94, 34); g("quotedblleft", q6(0,970)+q6(94,970), 94, 34)
g("quotesinglbase", q9(0,D), 0, 34); g("quotedblbase", q9(0,D)+q9(94,D), 94, 34)
g("parenleft", f"M76,1040C-25,860 -25,140 76,-40", 76, 30, 16)
g("parenright", f"M0,1040C101,860 101,140 0,-40", 76, 16, 30)
g("bracketleft", "M72,1040H0V-40H72", 72, 30, 16); g("bracketright", "M0,1040H72V-40H0", 72, 16, 30)
g("braceleft", "M100,1040C50,1040 40,1010 40,960V590C40,530 30,500 0,500C30,500 40,470 40,410V40C40,-10 50,-40 100,-40", 100, 18, 16)
g("braceright", "M0,1040C50,1040 60,1010 60,960V590C60,530 70,500 100,500C70,500 60,470 60,410V40C60,-10 50,-40 0,-40", 100, 16, 18)
g("slash", "M0,-40L150,1040", 150, 14); g("backslash", "M0,1040L150,-40", 150, 14)
g("bar", "M0,-80V1080", 0, 40)
g("hyphen", "M0,500H90", 90, 26); g("endash", "M0,500H190", 190, 26); g("emdash", "M0,500H380", 380, 26)
g("underscore", "M0,-60H200", 200, 0)
g("plus", ["M0,500H170","M85,415V585"], 170); g("minus", "M0,500H170", 170)
g("equal", ["M0,440H170","M0,560H170"], 170)
g("multiply", ["M0,430L140,570","M0,570L140,430"], 140, 40)
g("divide", ["M0,500H170", dot(85,610), dot(85,390)], 170)
g("plusminus", ["M0,540H170","M85,455V625","M0,370H170"], 170)
g("less", "M150,620L0,500L150,380", 150); g("greater", "M0,620L150,500L0,380", 150)
g("guilsinglleft", "M70,620L0,500L70,380", 70, 26); g("guilsinglright", "M0,620L70,500L0,380", 70, 26)
g("guillemotleft", ["M70,620L0,500L70,380","M170,620L100,500L170,380"], 170, 26)
g("guillemotright", ["M0,620L70,500L0,380","M100,620L170,500L100,380"], 170, 26)
g("asterisk", [f"M70,{T}V780", "M-10,930L150,826", "M-10,826L150,930"], 140, 30)
g("asciicircum", f"M0,820L70,{T}L140,820", 140)
g("asciitilde", "M0,470C20,560 70,560 95,500C120,440 170,440 190,530", 190)
g("grave", "M0,976L60,880", 60, 30)
g("degree", oval(0,90,840,T,60), 90, 26)
g("numbersign", ["M42,150L82,850","M138,150L178,850","M0,380H200","M20,620H220"], 220, 22)
g("percent", [oval(0,90,660,T,70), oval(180,270,B,340,70), f"M40,{B}L230,{T}"], 270, 26)
g("ampersand", [oval(8,122,M,T), f"M65,{M}C20,{M} 0,{M-45} 0,{M-100}V124C0,64 28,{B} 82,{B}C160,{B} 200,110 200,{HI}", f"M65,{M}L212,{B}"], 212, SB, 16)
g("at", f"M176,330V670{arch(176,80,740,70)}V330{bowl(80,176,260,70)}C176,230 256,230 256,330V{T-A-20}{arch(256,0,T,A+20)}V{B+A+20}C0,60 60,{B} 130,{B}H200", 256)
g("dollar", G["S"][0]+[f"M65,{T}V1070", f"M65,{B}V-70"])
g("cent", [f"M{W},600V700{arch(W,0,800)}V300{bowl(0,W,200)}V400", "M65,800V900","M65,200V100"])
g("Euro", [f"M{W},700V{T-A}{arch(W,0)}V{B+A}{bowl(0,W)}V{LOW}", f"M-34,{M}H84", f"M-34,{M+115}H84"], W, 46, 28)
g("sterling", [f"M{W+10},700V{T-A}{arch(W+10,20)}V240C20,120 10,60 -10,{B}H{W+10}", f"M-20,{M}H90"], W+10, 34, 22)
g("yen", [f"M0,{T}V{M+350}C0,{M+190} 22,{M+115} 70,{M+115}C118,{M+115} 140,{M+190} 140,{M+350}V{T}", f"M70,{M+115}V{B}", f"M0,{M}H140", f"M0,{M-110}H140"], 140, 28)
g("rupee", [f"M0,{T}H150", "M0,800H150", f"M0,{T}H34{topR(34,120)}V{M+225}C120,{M+85} 100,{M} 40,{M}H0L130,{B}"], 150, 20, 14)
def ring(s): return [oval(0,300,350,T,190)]+s
g("copyright", ring(["M192,728C192,795 108,795 108,728V597C108,530 192,530 192,597"]), 300, 26)
g("registered", ring(["M108,540V785H140C205,785 205,665 140,665H108","M150,665L194,540"]), 300, 26)
g("trademark", [f"M0,{T}H90",f"M45,{T}V700",f"M150,700V{T}L205,790L260,{T}V700"], 260, 20)
g("ordfeminine", [f"M100,660V{T-60}{arch(100,0,T,60)}V{T-75}", oval(0,100,660,830,55)], 100, 28)
g("ordmasculine", oval(0,100,660,T,60), 100, 28)
g("paragraph", [f"M180,{B}V{T}H70{topR(70,0)}V{M+285}C0,{M+190} 25,{M+165} 95,{M+165}", f"M95,{B}V{T}"], 180, 24)
g("section", [oval(0,W,330,670), f"M{W},820V{T-A}{arch(W,0)}V500", f"M{W},500V{B+A}{bowl(W,0)}V180"])

# ---- extra letters
g("AE", [f"M0,{B}V{T-A}{topL(0,65)}H230", f"M{W},{T}V{B}H230", f"M0,{M}H214"], 230, SB, 18)
g("OE", [f"M230,{T}H65{topR(65,0)}V{B+A}{topL(0,65,B,-A)}H230", f"M{W},{T}V{B}", f"M{W},{M}H214"], 230, SB, 18)
g("Oslash", G["O"][0]+[f"M-24,-20L{W+24},1020"])
g("Eth", G["D"][0]+[f"M-36,{M}H60"], W, 72, SB)
g("Thorn", [STEM, f"M0,800H50{topR(50,W,800)}{RB}"], W, SB, 26)
g("Lslash", G["L"][0]+[f"M-40,{M-62}L62,{M+62}"], 100, 72, 14)
g("Hbar", G["H"][0]+[f"M-34,830H{W+34}"], W, 66)
g("Tbar", G["T"][0]+[f"M4,{M}H88"], 92, 13)
g("Germandbls", [f"M0,{B}V{T-A}{arch(0,W)}{RB[:-1]}56", f"{SHO}V{B+A}{topL(W,62,B,-A)}"])
g("notdef", f"M0,{B}V{T}H{W}V{B}Z")

# ---- accents, drawn around x=0
ACC = {
 "\u0300": ["M-36,1165L26,1075"], "\u0301": ["M36,1165L-26,1075"],
 "\u0302": ["M-52,1075L0,1160L52,1075"], "\u030C": ["M-52,1160L0,1075L52,1160"],
 "\u0303": ["M-62,1090C-48,1160 -20,1150 0,1118C20,1086 48,1076 62,1146"],
 "\u0308": [dot(-48,1118), dot(48,1118)], "\u0307": [dot(0,1118)],
 "\u0304": ["M-56,1115H56"], "\u0306": ["M-54,1160C-50,1060 50,1060 54,1160"],
 "\u030A": [oval(-40,40,1070,1170,50)], "\u030B": ["M-10,1165L-50,1075","M66,1165L26,1075"],
 "\u0327": [f"M0,{B}V-30C50,-30 50,-120 -30,-115"], "\u0328": [f"M0,{B}C-45,-30 -45,-115 30,-105"],
 "\u0326": ["M8,-84C8,-120 -4,-140 -20,-160"],
 "\u0312": ["M-8,1080C-8,1118 4,1142 22,1165"],
}
MARKNAME = {"\u0300":"grave","\u0301":"acute","\u0302":"circumflex","\u030C":"caron","\u0303":"tilde","\u0308":"dieresis",
 "\u0307":"dot","\u0304":"macron","\u0306":"breve","\u030A":"ring","\u030B":"dblacute","\u0327":"cedilla","\u0328":"ogonek","\u0326":"comma","\u0312":"commaabove"}
def shift(d, dx):
    p = pathops.Path(); parse_path(d, TransformPen(p.getPen(glyphSet=None), (1,0,0,1,dx,0))); return p

# ---- widths: stretch skeletons sideways; the stroke is added afterwards so it stays 48
FULL = 1000*2/9 - SW          # skeleton width of a 9:2 letter
PROP = FULL/202               # keeps the other characters in proportion
WIDEN = {n: FULL/G[n][1] for n in "A B C D G H K O P Q R S U X Y zero two three four five six seven eight nine dollar Euro yen cent Oslash Eth Thorn Hbar Germandbls".split()}
WIDEN.update(E=1.5, F=1.5, L=1.5, Lslash=1.5, T=1.6, Tbar=1.6, J=1.5, Z=1.5, N=FULL/G["N"][1], V=1.42, M=1.7 if BOLD else 1.5, W=1.85 if BOLD else 1.4,
    AE=1.5, OE=1.5, one=1.3, sterling=1.45, rupee=1.4, ampersand=1.35, question=1.4, questiondown=1.4, at=1.3, percent=1.3,
    numbersign=1.25, section=1.4)
THIN = {}                     # bold only: dense symbols get a lighter stroke and more room
if BOLD:
    for n, f, sw in (("ampersand",1.75,68), ("at",1.62,58), ("percent",1.6,58), ("numbersign",1.7,64), ("copyright",1.25,54),
                     ("registered",1.25,54), ("trademark",1.45,54), ("asterisk",1.35,58), ("ellipsis",1.45,0), ("degree",1.3,60),
                     ("guillemotleft",1.4,66), ("guillemotright",1.4,66), ("quotedblleft",1.45,58), ("quotedblright",1.45,58),
                     ("quotedblbase",1.45,58), ("quoteleft",1,58), ("quoteright",1,58), ("quotesinglbase",1,58),
                     ("quotedbl",1.5,72), ("ordfeminine",0,60), ("ordmasculine",0,60), ("paragraph",0,70), ("asciitilde",1.2,72), ("Oslash",FULL/PROP/W,70), ("cent",FULL/PROP/W,76), ("oslash",0,70)):
        if f: WIDEN[n] = f/PROP
        if sw: THIN[n] = sw
    ACC["\u0308"] = [dot(-64,1122,44), dot(64,1122,44)]; ACC["\u0307"] = [dot(0,1122,50)]
    ACC["\u0303"] = ["M-78,1092C-60,1170 -26,1160 0,1122C26,1084 60,1074 78,1152"]
    ACC["\u030A"] = [oval(-54,54,1068,1182,57)]; ACC["\u0306"] = ["M-68,1168C-62,1058 62,1058 68,1168"]
    ACC["\u030B"] = ["M-22,1165L-66,1080","M84,1165L40,1080"]
for n in G:
    if n not in WIDEN: G[n] = ([("dot", i[1], 0) if isinstance(i, tuple) else i for i in G[n][0]],)+G[n][1:]
for n, f in WIDEN.items():
    s, w, l, r = G[n]
    if abs(w*f-FULL) > .01: f *= PROP
    if n == "one": l, r = 78, FULL+SW+2*SB-SW-78-w*f       # figures share one width
    G[n] = ([("dot", i[1], i[2]*(f-1)) if isinstance(i, tuple) else ("wide", i, f) for i in s], w*f, l, r)

# ---- lowercase, only in the plain Stambh build. x-height 2/3 of the caps, waist still at 1/3
MIXED = not CAPS
if MIXED:
    w, a, X, D = (164 if BOLD else 150), 105, 2000/3-SW/2, -250
    mw, dr, dy_ = (142, 58, 172) if BOLD else (122, 34, 150)     # half of m/w, i-dot radius and height
             # width, arch, x-height and descender centre lines
    HU, HD = X-140, B+140                           # open stroke ends
    def lc(n, s, wd=w, l=36, r=None):
        g(n, s, wd, l, r); G[n] = ([("dot", i[1], 0) if isinstance(i, tuple) else i for i in G[n][0]],)+G[n][1:]
    def e_(x): return f"M{x},{M}H{x+w}V{X-a}{arch(x+w,x,X,a)}V{B+a}{bowl(x,x+w,B,a)}V{HD}"
    hook = f"V{D+a}{bowl(w,0,D,a)}V{D+a+25}"
    o_, asc_ = oval(0,w,B,X,a), f"M0,{B}V{T}"
    a_ = [f"M0,{HU}V{X-a}{arch(0,w,X,a)}V{B}", oval(0,w,B,M,100)]
    lc("a", a_)
    lc("b", [asc_, o_]); lc("d", [f"M{w},{B}V{T}", o_])
    lc("c", f"M{w},{HU}V{X-a}{arch(w,0,X,a)}V{B+a}{bowl(0,w,B,a)}V{HD}", r=30)
    lc("e", e_(0), r=30)
    lc("f", [f"M118,{T}C66,{T} 42,{T-40} 42,{T-115}V{B}", f"M0,{X}H108"], 118, 16, 8)
    lc("g", [o_, f"M{w},{X}{hook}"]); lc("q", [o_, f"M{w},{X}V{D}"]); lc("p", [o_, f"M0,{X}V{D}"])
    lc("h", [asc_, f"M0,{X-a}{arch(0,w,X,a)}V{B}"])
    lc("dotlessi", f"M0,{B}V{X}", 0); lc("i", [f"M0,{B}V{X}", dot(0,X+dy_,dr)], 0)
    lc("j", [f"M88,{X}V{D+a}{bowl(88,0,D,a)}", dot(88,X+dy_,dr)], 88, 0, 36)
    lc("dotlessj", f"M88,{X}V{D+a}{bowl(88,0,D,a)}", 88, 0, 36)
    lc("k", [asc_, f"M{w},{X}V{M+150}C{w},{M+50} 118,{M} 48,{M}H0", f"M72,{M}C124,{M} {w},{M-38} {w},{M-95}V{B}"])
    lc("l", f"M0,{T}V{B+95}C0,{B+32} 24,{B} 72,{B}", 72, 36, 10)
    lc("m", [f"M0,{B}V{X-a}{arch(0,mw,X,a)}V{B}", f"M{mw},{X-a}{arch(mw,2*mw,X,a)}V{B}"], 2*mw)
    lc("n", f"M0,{B}V{X-a}{arch(0,w,X,a)}V{B}"); lc("o", o_)
    lc("r", f"M0,{B}V{X-a}{arch(0,120,X,a)}V{HU}", 120, 36, 16)
    lc("s", f"M{w},{HU}V{X-a}{arch(w,0,X,a)}V{M+120}C0,{M+45} 32,{M+20} {w/2},{M}C{w-32},{M-20} {w},{M-45} {w},{M-120}V{B+a}{bowl(w,0,B,a)}V{HD}", l=32)
    lc("t", [f"M42,870V{B+105}C42,{B+36} 66,{B} 118,{B}", f"M0,{X}H112"], 118, 16, 10)
    lc("u", f"M0,{X}V{B+a}{bowl(0,w,B,a)}V{X}")
    lc("v", f"M0,{X}L79,{B}L158,{X}", 158, 18)
    lc("w", [f"M0,{X}V{B+a}{bowl(0,mw,B,a)}V{M}", f"M{mw},{B+a}{bowl(mw,2*mw,B,a)}V{X}"], 2*mw)
    lc("x", [f"M0,{X}L{w},{B}", f"M{w},{X}L0,{B}"], w, 18)
    lc("y", [f"M0,{X}V{B+a}{bowl(0,w,B,a)}", f"M{w},{X}{hook}"])
    lc("z", f"M0,{X}H142L0,{B}H142", 142, 20)
    lc("ae", a_+[e_(w)], 2*w, r=30); lc("oe", [o_, e_(w)], 2*w, r=30)
    lc("oslash", [o_, f"M-20,-14L{w+20},{X+38}"])
    lc("eth", [o_, f"M{w},{X-a}C{w},790 110,900 34,{T}", "M40,790L158,900"])
    lc("thorn", [o_, f"M0,{T}V{D}"]); lc("dcroat", [f"M{w},{B}V{T}", o_, f"M74,830H{w+40}"], r=50)
    lc("hbar", [asc_, f"M0,{X-a}{arch(0,w,X,a)}V{B}", "M-40,830H84"], l=50)
    lc("lslash", [f"M0,{T}V{B+95}C0,{B+32} 24,{B} 72,{B}", "M-44,470L48,570"], 72, 60, 10)
    lc("tbar", [f"M42,870V{B+105}C42,{B+36} 66,{B} 118,{B}", f"M0,{X}H112", f"M0,{M}H92"], 118, 16, 10)

# ---- stand-alone and combining accents
SPACING = {0xA8:("dieresis","\u0308"), 0xAF:("macron","\u0304"), 0xB4:("acute","\u0301"), 0xB8:("cedilla","\u0327"), 0x2C6:("circumflex","\u0302"),
    0x2C7:("caron","\u030C"), 0x2D8:("breve","\u0306"), 0x2D9:("dotaccent","\u0307"), 0x2DA:("ring","\u030A"), 0x2DB:("ogonek","\u0328"),
    0x2DC:("tilde","\u0303"), 0x2DD:("hungarumlaut","\u030B")}
TOPS = "\u0300\u0301\u0302\u0303\u0304\u0306\u0307\u0308\u030A\u030B\u030C"
BELOW = "\u0326\u0327\u0328"
COMB = {m: MARKNAME[m]+"comb" for m in TOPS+BELOW}
cmap = {}
for cp, (n, m) in SPACING.items():
    G[n] = ([], 150 if BOLD else 124, 34, 34, m); cmap[cp] = n
for m, n in COMB.items(): G[n] = ([], 0, 0, 0, m); cmap[ord(m)] = n
LOWER = {n for n, _ in SPACING.values()} - {"cedilla", "ogonek"} if MIXED else set()   # sit at lowercase height
for ch, n in {"ª":"ordfeminine","º":"ordmasculine","¶":"paragraph","ȷ":"dotlessj" if MIXED else "J"}.items(): cmap[ord(ch)] = n
for c in range(65, 91): cmap[c] = chr(c); cmap[c+32] = chr(c)
for i, n in enumerate("zero one two three four five six seven eight nine".split()): cmap[48+i] = n
for ch, n in {" ":"space",".":"period","·":"periodcentered","•":"bullet",":":"colon",",":"comma",";":"semicolon","…":"ellipsis",
 "!":"exclam","¡":"exclamdown","?":"question","¿":"questiondown","'":"quotesingle",'"':"quotedbl","’":"quoteright","‘":"quoteleft",
 "”":"quotedblright","“":"quotedblleft","‚":"quotesinglbase","„":"quotedblbase","(":"parenleft",")":"parenright","[":"bracketleft",
 "]":"bracketright","{":"braceleft","}":"braceright","/":"slash","\\":"backslash","|":"bar","-":"hyphen","–":"endash","—":"emdash",
 "_":"underscore","+":"plus","−":"minus","=":"equal","×":"multiply","÷":"divide","±":"plusminus","<":"less",">":"greater",
 "‹":"guilsinglleft","›":"guilsinglright","«":"guillemotleft","»":"guillemotright","*":"asterisk","^":"asciicircum","~":"asciitilde",
 "`":"grave","°":"degree","#":"numbersign","%":"percent","&":"ampersand","@":"at","$":"dollar","¢":"cent","€":"Euro","£":"sterling",
 "¥":"yen","₹":"rupee","©":"copyright","®":"registered","™":"trademark","§":"section","\u00a0":"space","\u00ad":"hyphen",
 "Æ":"AE","æ":"AE","Œ":"OE","œ":"OE","Ø":"Oslash","ø":"Oslash","Ð":"Eth","ð":"Eth","Đ":"Eth","đ":"Eth","Þ":"Thorn","þ":"Thorn",
 "Ł":"Lslash","ł":"Lslash","Ħ":"Hbar","ħ":"Hbar","Ŧ":"Tbar","ŧ":"Tbar","ß":"Germandbls","ẞ":"Germandbls","ı":"I"}.items():
    cmap[ord(ch)] = n

def outline(strokes, w=0, mark=None, hang=False, dy=0, sw=SW):
    """expand each skeleton stroke with round caps/joins and merge into one clean outline"""
    out = pathops.Path()
    def add(items, dx, mark_pass=False, dy=0):
        for s in items:
            isdot = isinstance(s, tuple) and s[0] == "dot"
            fx, sh = (s[2], 0) if isinstance(s, tuple) and not isdot else (1, 0)
            if isdot and s[2] and not mark_pass: sh = s[2]
            p = pathops.Path()
            parse_path(s[1] if isinstance(s, tuple) else s, TransformPen(p.getPen(glyphSet=None), (K*fx,0,0,K,(dx+sh)*K,dy*K)))
            if not isdot:
                p.stroke((min(sw, 60) if mark_pass and sw > 60 else sw)*K, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
            p.convertConicsToQuads(.02)
            p.simplify(fix_winding=True)
            out.addPath(p)
    add(strokes, 0)
    if mark: add(ACC[mark], w if hang else w/2, True, dy)
    out.simplify(fix_winding=True, clockwise=True)
    return out

if MIXED:
    for c in range(97, 123): cmap[c] = chr(c)
    for ch, n in {"æ":"ae","œ":"oe","ø":"oslash","ð":"eth","þ":"thorn","đ":"dcroat","ħ":"hbar","ł":"lslash","ŧ":"tbar","ı":"dotlessi"}.items(): cmap[ord(ch)] = n
for cp in list(range(0xC0, 0x180)) + [0x218,0x219,0x21A,0x21B,0x1E80,0x1E81,0x1E82,0x1E83,0x1E84,0x1E85,0x1EF2,0x1EF3]:
    d = unicodedata.normalize("NFD", chr(cp))
    if len(d) == 2 and d[1] == "\u0327" and d[0].upper() in "GKLNR":      # Latvian uses a comma, above the g
        d = d[0] + ("\u0312" if d[0] == "g" and MIXED else "\u0326")
    side = {"L": 0, "l": 0, "t": 42, "d": G["d"][1] if MIXED else 0}.get(d[0]) if len(d) == 2 and d[1] == "\u030C" else None
    if side is not None and (MIXED or d[0] in "Ll"):                       # Czech and Slovak apostrophe-style caron
        b = d[0] if MIXED else "L"; s, w, l, r = G[b]; x = side + SW + 46
        G[b+"caron"] = (list(s)+[f"M{x},{T}L{x-12},{T-120}"], max(w, x), l, max(r, 24)); cmap[cp] = b+"caron"
        continue
    if len(d) == 2 and d[1] in ACC and d[0].upper() in G:
        b = d[0] if MIXED else d[0].upper(); n = b + MARKNAME[d[1]]
        if n not in G:
            s, w, l, r = G["dotlessi" if b == "i" else b]
            pad = 62 - w/2 - l + 20 if w < 60 else 0      # keep accents on I off the neighbours
            G[n] = (s, w, l+max(0,pad), r+max(0,pad), d[1])
        cmap[cp] = n

FIGW = W + SW + 2*SB
order = [".notdef"] + [n for n in G if n != "notdef"]
glyphs, hmtx = {}, {}
for n in order:
    s, w, l, r, *mk = G["notdef" if n == ".notdef" else n]
    ink = SW if s else 0
    adv = w + ink + l + r
    o = outline(s, w, mk[0] if mk else None, n in ("Aogonek", "aogonek"), -1000/3 if n in LOWER else 0 if not s else -1000/3 if n[0] in "aceginorsuwyz" and mk and mk[0] < "\u0326" else 0, THIN.get(n, SW))
    pen = TTGlyphPen(None)
    o.draw(TransformPen(Cu2QuPen(pen, 0.8), (1,0,0,1,(l+ink/2)*K,0)))
    gl = pen.glyph()
    if gl.numberOfContours: gl.coordinates.toInt()
    glyphs[n] = gl
    hmtx[n] = round(adv*K)
FILE = NAME.replace(" ", "")
fb = FontBuilder(UPM, isTTF=True)
fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs)
gt = fb.font["glyf"]
fb.setupHorizontalMetrics({n: (hmtx[n], getattr(gt[n], "xMin", 0) or 0) for n in order})
asc, desc = 1900, -500      # 1.2 line height, capitals centred
fb.setupHorizontalHeader(ascent=asc, descent=desc)
fb.setupNameTable(mac=False, nameStrings=dict(familyName=NAME, styleName=STYLE, uniqueFontIdentifier=f"{FILE}-{STYLE} {VERSION}", fullName=f"{NAME} {STYLE}",
    copyright=COPYRIGHT, licenseDescription=LICENSE, licenseInfoURL="https://openfontlicense.org",
    psName=f"{FILE}-{STYLE}", version=f"Version {VERSION}",
    description="Tall, condensed monoline display type inspired by hand lettering by abhaycalligraphy."))
fb.setupOS2(version=4, sTypoAscender=asc, sTypoDescender=desc, sTypoLineGap=0, usWinAscent=asc, usWinDescent=-desc, fsSelection=(0x20 if BOLD else 0x40)|0x80,
    sCapHeight=1400, sxHeight=933 if MIXED else 1400, usWeightClass=700 if BOLD else 400, usWidthClass=2, achVendID="NONE", fsType=0)
fb.font["head"].fontRevision = float(VERSION)
fb.font["OS/2"].recalcUnicodeRanges(fb.font); fb.font["OS/2"].recalcCodePageRanges(fb.font); fb.font["OS/2"].recalcAvgCharWidth(fb.font)
fb.setupPost(underlinePosition=-120, underlineThickness=67)
fam = lambda b: "[" + " ".join([b]+[n for n in G if n[:1]==b and n[1:] in MARKNAME.values()]) + "]"
k = lambda v: round(v*K)
LCK = "" if not MIXED else f"enum pos {fam('T')} [a c e g m n o p q r s u v w x y z] {k(-52)}; enum pos [F P] [a c e g o q s] {k(-14)}; enum pos [r f] [period comma] {k(-40)};"
MARKS = "\n".join([f"markClass {COMB[m]} <anchor 0 0> @top;" for m in TOPS]+[f"markClass {COMB[m]} <anchor 0 0> @bottom;" for m in BELOW])
BASES = []
for n in [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz" if c in G] + [c for c in ("dotlessi", "dotlessj") if c in G]:
    s, w, l, *_ = G[n]
    low = n in ("dotlessi", "dotlessj") or n in "acegmnopqrsuvwxyz"
    top = 88 if n == "dotlessj" else w/2
    BASES.append(f"pos base {n} <anchor {round((l+SW/2+top)*K)} {round(-1000/3*K) if low else 0}> mark @top <anchor {round((l+SW/2+(w if n in 'Aa' else w/2))*K)} 0> mark @bottom;")
CCMP = "" if not MIXED else "feature ccmp { lookup dotless { sub [i j]' @top by [dotlessi dotlessj]; } dotless; } ccmp;"
addOpenTypeFeaturesFromString(fb.font, f"""
languagesystem DFLT dflt; languagesystem latn dflt;
{MARKS}
{CCMP}
feature mark {{ {" ".join(BASES)} }} mark;
feature kern {{
  enum pos {fam('L')} {fam('T')} {k(-70)}; enum pos {fam('L')} [V {fam('Y')[1:-1]}] {k(-38)};
  enum pos {fam('T')} {fam('J')} {k(-10)};
  enum pos [{fam('T')[1:-1]} F V] [period comma ellipsis] {k(-40)}; enum pos [P {fam('Y')[1:-1]}] [period comma ellipsis] {k(-28)};
  enum pos [period comma] [{fam('T')[1:-1]} V] {k(-36)};
  {LCK}
}} kern;""")
# screen smoothing for unhinted outlines, mainly for Windows
gasp = fb.font["gasp"] = newTable("gasp"); gasp.version = 1; gasp.gaspRange = {0xFFFF: 0x0F}
prep = fb.font["prep"] = newTable("prep"); prep.program = Program()
prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
fb.font["head"].flags |= 8; fb.font["head"].macStyle = int(BOLD)
os.makedirs("fonts/ttf", exist_ok=True); os.makedirs("fonts/webfonts", exist_ok=True)
fb.save(f"fonts/ttf/{FILE}-{STYLE}.ttf")
fb.font.flavor = "woff2"; fb.font.save(f"fonts/webfonts/{FILE}-{STYLE}.woff2")
print(len(order), "glyphs,", len(cmap), "characters; max points", max((len(x.coordinates) if x.numberOfContours else 0) for x in glyphs.values()))
