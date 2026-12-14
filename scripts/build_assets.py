"""Builds every static animated asset. Edit the text below, then: python scripts/build_assets.py"""
import math, random
from theme import *

FADE = ".f{animation:f .7s ease both}@keyframes f{from{opacity:0}}"
random.seed(7)

# ---------- hero ----------
css = FADE + """.cv{animation:type 1.4s steps(22) both}@keyframes type{from{transform:translateX(0)}}
.cv{transform:translateX(520px)}.scan{animation:sc 5s ease-in-out infinite alternate}@keyframes sc{to{transform:translateY(250px)}}
.dr{animation:dr 12s ease-in-out infinite alternate}@keyframes dr{to{transform:translate(14px,-18px)}}
.spin{transform-origin:520px 84px;animation:sp 14s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}
.r1,.r2{animation:r 8s linear infinite}.r2{animation-delay:4s}.r1{opacity:1}.r2{opacity:0}
@keyframes r{0%,45%{opacity:1}50%,95%{opacity:0}100%{opacity:1}}"""
b = "".join(f"<circle class='dr' cx='{random.randint(10,590)}' cy='{random.randint(20,285)}' r='{random.choice([1,1.5,2])}' fill='{random.choice([CYAN,VIOLET])}' opacity='.45' style='animation-delay:-{random.randint(0,11)}s'/>" for _ in range(34))
for i, s in enumerate(["> boot perception_lab", "> sensors ......... ready", "> operator ........ identified"]):
    b += t(32, 40 + i*22, s, 14, DIM, extra=f"class='f' style='animation-delay:{i*.5}s'")
b += t(30, 168, "SAAD IMRAN", 56, TEXT, False, "font-weight='800' letter-spacing='4'")
b += f"<rect class='cv' x='28' y='116' width='470' height='68' fill='{BG}' style='animation-delay:1.5s'/>"
b += t(32, 212, "PERCEPTION LAB", 17, CYAN, extra="letter-spacing='7'")
b += t(32, 250, "Computer Vision Engineer in progress", 17, ICE, False, "class='r1'")
b += t(32, 250, "Learning perception: detection and tracking", 17, VIOLET, False, "class='r2'")
b += t(32, 278, "Software Engineering, final year. Karachi.", 14, DIM, False)
b += f"<g class='spin' fill='none'><circle cx='520' cy='84' r='44' stroke='{CYAN}' stroke-dasharray='50 19' opacity='.8'/><circle cx='520' cy='84' r='34' stroke='{VIOLET}' stroke-dasharray='8 10'/></g>"
b += f"<path d='M520 30V46M520 122V138M466 84H482M558 84H574' stroke='{CYAN}'/>" + t(520, 92, "SI", 24, TEXT, extra="text-anchor='middle' font-weight='700'")
b += f"<g class='scan'><rect y='14' width='600' height='2' fill='{CYAN}' opacity='.55'/><rect y='16' width='600' height='22' fill='{CYAN}' opacity='.05'/></g>"
save("hero/hero.svg", 300, b, css, "Saad Imran, Perception Lab")

# ---------- detection ----------
def shape(kind, c):
    if kind == "car": return f"<path d='M8 34h80v-12l-14-3-12-13H30L18 20l-10 3z' fill='{c}' opacity='.25'/><circle cx='28' cy='35' r='7' fill='{c}' opacity='.5'/><circle cx='70' cy='35' r='7' fill='{c}' opacity='.5'/>"
    return f"<circle cx='22' cy='12' r='8' fill='{c}' opacity='.4'/><path d='M12 24h20l3 28h-7l-2 24h-6l-2-24H9z' fill='{c}' opacity='.25'/>"

def box(w, h, label, c):
    return (f"<rect width='{w}' height='{h}' fill='none' stroke='{c}' stroke-width='1.6'/>"
            f"<rect y='-19' width='{len(label)*8+10}' height='19' fill='{c}'/>" + t(5, -5, label, 13, BG, extra="font-weight='700'"))

def panel_head(title, note):
    return t(20, 30, title, 15, CYAN, extra="letter-spacing='2'") + t(580, 30, note, 13, DIM, extra="text-anchor='end'")

b = panel_head("01 / OBJECT DETECTION", "SIMULATION")
b += f"<path d='M20 232H580' stroke='{LINE}' stroke-width='2'/>"
for i, (kind, x, y, w, h, label, c) in enumerate([("car",60,175,100,48,"car 0.94",CYAN), ("person",270,132,46,84,"person 0.89",VIOLET), ("car",430,175,100,48,"car 0.91",CYAN)]):
    b += f"<g transform='translate({x},{y})'><g transform='translate(0,{3 if kind=='car' else 4})'>{shape(kind,c)}</g><g class='d' style='animation-delay:{i*.6}s'>{box(w,h,label,c)}</g></g>"
b += f"<rect class='sw' x='0' y='44' width='3' height='196' fill='{CYAN}' opacity='.5'/>"
css = """.d{animation:d 5s ease infinite both}@keyframes d{0%{opacity:0}12%,85%{opacity:1}100%{opacity:0}}
.sw{animation:sw 5s linear infinite}@keyframes sw{to{transform:translateX(597px)}}"""
save("detection/detection.svg", 250, b, css, "Simulated object detection")

# ---------- tracking ----------
b = panel_head("02 / MULTI-OBJECT TRACKING", "SIMULATION")
tracks = [("ID 01", CYAN, "M50 100C160 70 240 200 350 170S500 80 520 110", 11),
          ("ID 02", VIOLET, "M520 200C420 230 330 80 230 100S100 220 60 190", 13),
          ("ID 03", ICE, "M80 220C180 150 300 250 390 215S480 150 515 190", 9)]
for label, c, d, dur in tracks:
    b += f"<path d='{d}' fill='none' stroke='{c}' stroke-width='1.5' stroke-dasharray='3 7' opacity='.55'/>"
    b += (f"<g><animateMotion dur='{dur}s' repeatCount='indefinite' path='{d}' keyPoints='0;1;0' keyTimes='0;0.5;1' calcMode='linear'/>"
          f"<g transform='translate(-24,-18)'>{box(48,36,label,c)}</g><circle r='3.5' fill='{c}'/></g>")
save("tracking/tracking.svg", 260, b, "", "Simulated multi-object tracking with persistent IDs")

# ---------- radar ----------
b = panel_head("03 / RANGE SCAN", "SIMULATION")
cx, cy = 170, 170
b += "".join(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{LINE}' stroke-width='1.5'/>" for r in (40,80,120))
b += f"<path d='M50 170H290M170 50V290' stroke='{LINE}'/>"
b += f"<g class='sweep'><path d='M170 170L290 170A120 120 0 0 0 {cx+120*math.cos(-.7):.1f} {cy+120*math.sin(-.7):.1f}Z' fill='{CYAN}' opacity='.16'/><path d='M170 170H290' stroke='{CYAN}' stroke-width='2'/></g>"
targets = [("T-A", 35, 92, CYAN), ("T-B", 150, 64, VIOLET), ("T-C", 250, 104, CYAN)]
for n, ang, r, c in targets:
    x, y = cx + r*math.cos(math.radians(ang)), cy + r*math.sin(math.radians(ang))
    b += f"<g class='blip' style='animation-delay:{ang/360*6-6:.2f}s'><circle cx='{x:.0f}' cy='{y:.0f}' r='5' fill='{c}'/>" + t(f"{x+9:.0f}", f"{y+4:.0f}", n, 13, c) + "</g>"
b += f"<rect x='330' y='56' width='250' height='232' rx='10' fill='{PANEL}' opacity='.85' stroke='{LINE}'/>" + t(348, 84, "TARGET   BRG    RANGE", 14, DIM)
for i, (n, ang, r, c) in enumerate(targets):
    b += t(348, 114+i*26, f"{n}      {(ang+90)%360:03d}°   {r/10:4.1f} m", 14, c)
b += t(348, 214, "FOCUS AREAS", 13, DIM, extra="letter-spacing='2'")
for i, s in enumerate(["robotics", "autonomous perception", "intelligent systems"]):
    b += t(348, 236+i*20, "· " + s, 14, ICE)
css = ".sweep{transform-origin:170px 170px;animation:s 6s linear infinite}@keyframes s{to{transform:rotate(360deg)}}.blip{animation:bl 6s linear infinite}@keyframes bl{0%{opacity:1}100%{opacity:.2}}"
save("robotics/radar.svg", 310, b, css, "Simulated radar interface")

# ---------- arsenal ----------
b = panel_head("04 / TECHNICAL ARSENAL", "HONEST STATUS")
rows = [("IN MY PUBLIC CODE", CYAN, ["Python", "OpenCV", "Git"], ""),
        ("USED IN TRAINING AND PRACTICE", ICE, ["PyTorch", "YOLO", "ByteTrack"], ""),
        ("STILL LEARNING", VIOLET, ["ONNX", "Linux"], "stroke-dasharray='6 4'")]
n = 0
for r, (head, c, items, dash) in enumerate(rows):
    y = 62 + r*76
    b += t(20, y, head, 13, c, extra="letter-spacing='2'")
    for i, s in enumerate(items):
        x = 20 + i*188
        b += (f"<g class='f' style='animation-delay:{n*.15}s'><rect x='{x}' y='{y+12}' width='178' height='40' rx='8' fill='{PANEL}' stroke='{LINE}'/>"
              f"<rect class='edge' x='{x}' y='{y+12}' width='178' height='40' rx='8' fill='none' stroke='{c}' {dash or 'stroke-dasharray=\"60 376\"'} style='animation-delay:-{n*.6}s'/>"
              + t(x+89, y+38, s, 17, TEXT, extra="text-anchor='middle'") + "</g>"); n += 1
css = FADE + ".edge{animation:e 5s linear infinite}@keyframes e{to{stroke-dashoffset:-436}}"
save("animations/arsenal.svg", 286, b, css, "Python, OpenCV, Git, PyTorch, YOLO, ByteTrack; learning ONNX and Linux")

# ---------- projects ----------
def project(slug, name, status, lines, tags, c):
    b = f"<rect x='0' y='0' width='5' height='150' fill='{c}'/>"
    b += t(24, 36, name, 22, TEXT, False, "font-weight='700'") + t(578, 34, status, 13, c, extra="text-anchor='end'")
    for i, s in enumerate(lines): b += t(24, 66+i*22, s, 15, ICE, False)
    b += t(24, 130, tags, 13, DIM)
    b += f"<rect class='sh' x='-140' y='0' width='90' height='150' fill='{c}' opacity='.07' transform='skewX(-18)'/>"
    b += f"<rect class='ed' x='1' y='1' width='598' height='148' rx='13' fill='none' stroke='{c}' stroke-width='2' pathLength='1000' stroke-dasharray='120 880'/>"
    css = ".ed{animation:e 6s linear infinite}@keyframes e{to{stroke-dashoffset:-1000}}.sh{animation:sh 6s ease-in-out infinite}@keyframes sh{40%,100%{x:760px}}"
    save(f"projects/{slug}.svg", 150, b, css, f"{name}: {' '.join(lines)}")

project("motion-detector", "Motion Detector", "PUBLIC CODE", ["Finds moving vehicles in video with OpenCV MOG2", "background subtraction, morphology and contours."], "Python · OpenCV · open repository →", CYAN)
project("uav", "UAV Payload, ISSSP 2026", "IN PROGRESS", ["AI/CV technical lead on a supervised", "national-level UAV payload project."], "No public code yet", VIOLET)
project("malariascope", "MalariaScope", "HACKATHON", ["Malaria cell detection using MobileNetV2", "on the NIH cell image dataset."], "MobileNetV2 · no public repository linked", CYAN)
project("shifaa", "Shifaa", "PROTOTYPE", ["A health record platform for Pakistan with", "patient, doctor and lab pages on Firebase."], "HTML · Firebase · open repository →", VIOLET)

# ---------- divider and outro ----------
b = f"<path d='M20 20H580' stroke='{LINE}'/><path class='p' d='M20 20H580' stroke='{CYAN}' stroke-width='2' stroke-dasharray='70 700'/>"
b += f"<rect x='290' y='10' width='20' height='20' fill='{BG}' stroke='{VIOLET}' transform='rotate(45 300 20)'/>"
save("dividers/divider.svg", 40, b, ".p{animation:p 4s linear infinite}@keyframes p{from{stroke-dashoffset:70}to{stroke-dashoffset:-700}}", "divider")

b = ""
for i, s in enumerate(["> saving tracks ........ done", "> parking sensors ...... done", "> lab status ........... standing by"]):
    b += t(32, 40+i*24, s, 15, DIM, extra=f"class='l' style='animation-delay:{i*.8}s'")
b += t(32, 142, "Come and look at the engineering.", 24, TEXT, False, "font-weight='700'")
b += t(32, 172, "github.com/saad-imran2891", 15, CYAN) + f"<rect class='c' x='266' y='159' width='9' height='17' fill='{CYAN}'/>"
css = ".l{animation:l 9s ease infinite both}@keyframes l{0%{opacity:0}8%,90%{opacity:1}100%{opacity:0}}.c{animation:c 1s steps(1) infinite}@keyframes c{50%{opacity:0}}"
save("animations/outro.svg", 200, b, css, "Perception Lab outro")
