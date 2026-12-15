# -*- coding: utf-8 -*-
"""RadioTime: setup/RadioTime.xmp2 -> packaging/template.xml (MpeIndex-Schema)."""
import os
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\RadioTime"
SRC = os.path.join(ROOT, "setup", "RadioTime.xmp2")
OUT = os.path.join(ROOT, "packaging", "template.xml")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

tree = ET.parse(SRC)
root = tree.getroot()
print("Kinder:", [c.tag for c in root])
for tag in ("ProjectSettings", "PluginDependencies", "IsSkin", "UniqueFileList"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

ver = root.find("GeneralInfo/Version")
for k, v in zip(("Major", "Minor", "Build", "Revision"), (0, 7, 0, 999)):
    e = ver.find(k)
    if e is None:
        e = ET.SubElement(ver, k)
    e.text = str(v)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

for dep in root.findall("./Dependencies/Items/DependencyItem"):
    if (dep.findtext("Type") or "") == "MediaPortal":
        mv = dep.find("MinVersion")
        for k, val in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 0)):
            mv.find(k).text = str(val)
        xv = dep.find("MaxVersion")
        for k in ("Major", "Minor", "Build", "Revision"):
            xv.find(k).text = "*"
        dep.find("WarnOnly").text = "true"

# Skin-Gruppen entfernen (Ziele DefaultWide/[DEFAULT] existieren in 1.39 nicht mehr)
groups_items = root.find("Groups/Items")
for g in list(groups_items):
    if g.get("Name") in ("Skin", "GenericSkin"):
        print("Gruppe entfernt:", g.get("Name"))
        groups_items.remove(g)
# Icon-Parameter leeren (Datei liegt nicht neben dem Template)
for sp in root.findall("GeneralInfo/Params/Items/SectionParam"):
    if sp.get("Name") in ("Icon", "Online Icon"):
        sp.find("Value").text = ""

# PDB-Eintraege und Eintraege ohne Ziel entfernen
for parent in root.iter("Items"):
    for fi in list(parent):
        if fi.tag == "FileItem" and ((fi.findtext("LocalFileName") or "").lower().endswith(".pdb")
                                     or not (fi.findtext("DestinationFilename") or "").strip()):
            print("entfernt:", fi.findtext("LocalFileName"), "->", repr(fi.findtext("DestinationFilename")))
            parent.remove(fi)

changed = 0
for el in root.iter("LocalFileName"):
    t = (el.text or "").replace("/", "\\")
    low = t.lower()
    base = low.split("\\")[-1]
    if base == "radiotimeplugin.dll":
        new = "..\\build\\x64\\RadioTimePlugin.dll"
    elif base == "radiotimeopmlapi.dll":
        new = "..\\build\\x64\\RadioTimeOpmlApi.dll"
    else:
        new = "..\\setup\\" + t.replace("skin\\DefaultWide\\", "skin\\Blue3wide\\")
    if new != el.text:
        el.text = new
        changed += 1
print("LocalFileName ersetzt:", changed)

ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
print("geschrieben:", OUT)
for el in sorted({e.text for e in root.iter("LocalFileName")}):
    p = os.path.normpath(os.path.join(os.path.dirname(OUT), el.replace("\\", os.sep)))
    print("  ", "OK " if os.path.exists(p) else "FEHLT", el)
