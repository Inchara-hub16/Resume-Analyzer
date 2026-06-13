
from PyPDF2 import PdfReader

reader = PdfReader("resume.pdf") 
print ("number of pages: ",len(reader.pages)) #number of pages in resume
#first_page = reader.pages[0] #checks only first page 
#text=first_page.extract_text()
#print(first_page)
#now we need to find methods available in it
#methods is  func available in obj such as extract_text()
#print(dir(first_page)) #dir shows what all are there in first page of my resume("Show me everything this object contains.")
#while giving the output of the above you will get list of func 
text=""
for page in reader.pages:
   text=text+page.extract_text()
   
skills = {
    "python developer": ["Python", "SQL", "Git"],
    "frontend developer": ["HTML", "CSS", "JavaScript", "React"],
    "data scientist": ["Python", "Pandas", "NumPy", "Machine Learning"]
}
print("="*30)
print("Available roles:")
print("="*30)
for role in skills:
   print(role)
role = input("Enter role: ").lower()
if role in skills:
  selected_skills = skills[role]
else:
   print("Invalid Input")
   exit() #without exit if given an invalid input then ntg gets stored in selected_skills n gives error in further steps
text=text.lower()
found_count=0
total_skill=len(selected_skills)
print("="*30)
print("Resume Analyser")
print("="*30)

missing_skill=[]

   
for skill in selected_skills:
    if skill.lower() in text:
     print(skill+"\t""found")
     found_count=found_count+1
    else:
       print(skill + "\t" " not found")
       missing_skill.append(skill)
       
print("Skills Found:", found_count, "out of", total_skill)
if missing_skill:
   print("="*30)
   print("Missing skill")
   print("="*30)

   for skill in missing_skill:
       print(skill)
else:
   print("="*30)
   print("No skills missing")
   print("="*30)
     
score = (found_count / total_skill) * 100

print("Resume Score:", round(score, 2), "%")
report = ""

report = report + "Resume Analyzer Report\n"
report = report + "Role: " + role + "\n"
report = report + "Skills Found: " + str(found_count) + " out of " + str(total_skill) + "\n"
report = report + "Resume Score: " + str(round(score, 2)) + "%\n"
report=report+"Missing Skills:\n"
if missing_skill:
    report = report + "Missing Skills:\n"

    for skill in missing_skill:
        report = report + skill + "\n"
else:
    report = report + "No skills missing\n"
file = open("analysis.txt", "w")
file.write(report)
file.close()

print("Report saved successfully!")