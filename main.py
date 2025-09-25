import json
import csv
import xml.etree.ElementTree as ET
from xml.dom import minidom
# --- Step 1: Load JSON ---
with open("students.json") as f:
    students = json.load(f)

# --- Step 2: Filter students (grade >= 60) ---
students = [s for s in students if int(s["grade"]) >=60]

# --- Step 3: Rename keys (grade -> final_score) ---
for s in students:
    s["final_score"] = s.pop("grade")

# --- Step 4: Calculate average ---
average = sum(int(s["final_score"]) for s in students) / len(students)
print("Average grade of passing students:", average)

# --- Step 5: Write CSV ---
with open("students.csv","w",newline="") as f:
    writer = csv.DictWriter(f, fieldnames=students[2].keys())
    writer.writeheader()
    writer.writerows(students)
print("✅ CSV created with filtered & renamed data")

# --- Step 6: Write XML ---
root = ET.Element("students")
for s in students:
    student_elem = ET.SubElement(root, "student", id=str(s["id"]))
    ET.SubElement(student_elem, "name").text = s["name"]
    ET.SubElement(student_elem, "age").text = str(s["age"])
    ET.SubElement(student_elem, "final_score").text =str(s["final_score"])
#average as a separate element-
avg_elem = ET.SubElement(root, "average")
avg_elem.text = str(round(average, 2))

#
xml_str = ET.tostring(root)
pretty_xml = minidom.parseString(xml_str).toprettyxml(indent="  ")
#
with open("students.xml", "w") as f:
    f.write(pretty_xml)
print("✅ CSV converted to XML successfully!")

    
    