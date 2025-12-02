from io import BytesIO
import base64
import matplotlib.pyplot as plt
import csv
from core.models import Skill

def add_skills():
    source_file = 'greatugandajobs_skills.csv'
    # read the CSV file and store data in a list
    with open(source_file, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        reader.__next__()  # Skip header row
        for row in reader:
            skills = row[3]
            skill_list = [skill.strip() for skill in skills.split(',')]
            for skill_name in skill_list:
                slug = skill_name.lower().replace(' ', '-')
                if not skill_name:
                    continue  # Skip empty skill names
                # print(f'Processing skill: {skill_name} with slug: {slug}')
                try:
                    skill, created = Skill.objects.get_or_create(name=skill_name, slug=slug)
                    if created:
                        print(f'Skill "{skill_name}" added to the database.')
                    else:
                        print(f'Skill "{skill_name}" already exists in the database.')
                except Exception as e:
                    print(f'Error processing skill "{skill_name}": {e}')



def get_graph():
  buffer = BytesIO()
  plt.savefig(buffer, format='png')
  buffer.seek(0)
  image_png = buffer.getvalue()
  graph = base64.b64encode(image_png)
  graph = graph.decode('utf-8')
  buffer.close()
  return graph

def get_plot(x,y):
  plt.switch_backend('AGG')
  fig = plt.figure(figsize=(10,6))
  ax = fig.add_subplot(1,1,1)
  ax.plot(x,y)
  ax.set_title('Sample Plot')
  ax.set_xlabel('X-axis')
  ax.set_ylabel('Y-axis')
  graph = get_graph()
  return graph