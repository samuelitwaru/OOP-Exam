import json
import csv
from skills_extractor.main import SkillsExtractor, skills, get_skills_by_nlp, get_skills
json_file = 'data_acquisition/greatugandajobs.json'

with open(json_file, 'r') as file:
    data = file.read()
    jobs = json.loads(data)

# open csv and write headers
file = open('greatugandajobs_skills.csv', mode='w', newline='', encoding='utf-8')
writer = csv.writer(file)
writer.writerow(['title', 'company', 'date_posted', 'skills'])

for job in jobs:
    skills = get_skills(job['job_details'].lower())
    if not len(skills):
        print("No skills found with keyword matching. Trying NLP...")
        try:
            skills = get_skills_by_nlp(job['job_details'].lower())
        except Exception as e:
            print(f"Error using NLP skill extraction: {e}")
    print("Extracted Skills:", skills)

    writer.writerow([job['title'], job['company'], job['date_posted'], ', '.join(skills)])
file.close()
