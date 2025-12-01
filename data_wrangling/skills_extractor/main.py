from openai import OpenAI
import json


skills =  [
    "Python",
    "JavaScript",
    "TypeScript",
    "Java",
    "C#",
    "C++",
    "Go",
    "Rust",
    "Ruby",
    "Kotlin",
    "Swift",
    "PHP",
    "SQL",
    "HTML5",
    "CSS3",
    "SCSS",
    "JavaScript",
    "React",
    "Angular",
    "Vue.js",
    "Next.js",
    "Tailwind CSS",
    "Bootstrap",
    "Node.js",
    "Express.js",
    "Django",
    "Flask",
    "FastAPI",
    "Spring Boot",
    "ASP.NET Core",
    "Laravel",
    "Flutter",
    "React Native",
    "Android (Kotlin/Java)",
    "iOS (Swift/Objective-C)",
    "AWS",
    "Azure",
    "Google Cloud",
    "Docker",
    "Kubernetes",
    "Terraform",
    "Jenkins",
    "GitHub Actions",
    "CI/CD",
    "Linux",
    "Pandas",
    "NumPy",
    "scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Matplotlib",
    "Seaborn",
    "Plotly",
    "SQL",
    "Power BI",
    "Tableau",
    "Spark",
    "Hadoop",
    "Penetration Testing",
    "Network Security",
    "SIEM",
    "Kali Linux",
    "OWASP Top 10",
    "Cryptography",
    "Incident Response",
    "Ethical Hacking",
    "MySQL",
    "PostgreSQL",
    "SQL Server",
    "MongoDB",
    "Redis",
    "Cassandra",
    "Elasticsearch",
    "Git",
    "System Design",
    "Microservices",
    "REST APIs",
    "GraphQL",
    "Design Patterns",
    "Agile",
    "Scrum",
    "Unit Testing",
    "Generative AI",
    "LLMs",
    "Computer Vision",
    "NLP",
    "Reinforcement Learning",
    "Blockchain",
    "Web3",
    "Robotics"
]


def get_skills_by_nlp(text):
  API_KEY = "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"
  SITE_URL = ""
  APP_NAME = ""

  client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=f"{API_KEY}",
  )

  MODEL_0 = "openai/gpt-3.5-turbo"
  MODEL_1 = "anthropic/claude-3.5-sonnet"
  MODEL_2 = "openai/gpt-4o"
  MODEL_3 = "google/gemini-pro-1.5"

  prompt = "Summarize by listing tech skills required for the job description. Use these json categories of skills: {skills}. return a python list of tech skills only."
  content = f"{text}. {prompt}"
  completion = client.chat.completions.create(

    extra_headers={
      "HTTP-Referer": f"{SITE_URL}", # Optional, for including your app on openrouter.ai rankings.
      "X-Title": f"{APP_NAME}", #Optional. Shows in rankings on openrouter.ai.
    },
    model=MODEL_2,
    messages=[
      {
        "role": "user",
        "content": content
      }
    ]
  )
  text = completion.choices[0].message.content
  i = text.find('[')
  j = text.rfind(']') + 1
  text = text[i:j]
  return json.loads(text)

def get_skills(text):
  text = text.lower()
  found_skills = []
  for skill in skills:
    if skill.lower() in text:
      found_skills.append(skill)
  return found_skills

class SkillsExtractor:

    def get_skills_by_nlp(self, text):
      API_KEY = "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"
      SITE_URL = ""
      APP_NAME = ""

      client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=f"{API_KEY}",
      )

      MODEL_0 = "openai/gpt-3.5-turbo"
      MODEL_1 = "anthropic/claude-3.5-sonnet"
      MODEL_2 = "openai/gpt-4o"
      MODEL_3 = "google/gemini-pro-1.5"

      prompt = "Summarize by listing tech skills required for the job description. Use these json categories of skills: {skills}. return a python list of tech skills only."
      content = f"{text}. {prompt}"
      completion = client.chat.completions.create(

        extra_headers={
          "HTTP-Referer": f"{SITE_URL}", # Optional, for including your app on openrouter.ai rankings.
          "X-Title": f"{APP_NAME}", #Optional. Shows in rankings on openrouter.ai.
        },
        model=MODEL_2,
        messages=[
          {
            "role": "user",
            "content": content
          }
        ]
      )
      text = completion.choices[0].message.content
      i = text.find('[')
      j = text.rfind(']') + 1
      text = text[i:j]
      return json.loads(text)

    def get_skills(self,text):
      text = text.lower()
      found_skills = []
      for skill in skills:
        if skill.lower() in text:
          found_skills.append(skill)
      return found_skills
    
extractor = SkillsExtractor()
if __name__ == "__main__":
    job_description = """
    We are looking for a skilled software engineer with experience in Python, JavaScript, and cloud technologies like AWS and Docker. Familiarity with machine learning frameworks such as TensorFlow or PyTorch is a plus. The candidate should also have knowledge of database management systems like PostgreSQL and MongoDB.
    """
    skills_found = extractor.get_skills_by_nlp(job_description)
    print("Extracted Skills using NLP:", skills_found)
    
    skills_found_simple = extractor.get_skills(job_description)
    print("Extracted Skills using Simple Matching:", skills_found_simple)