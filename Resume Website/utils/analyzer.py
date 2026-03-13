import spacy
import re
from collections import Counter

# Load the English NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except Exception as e:
    print(f"Warning: en_core_web_sm not found. {e}")
    nlp = None

# Predefined dictionary for comprehensive matching
KNOWN_SKILLS = {
    'python', 'java', 'c++', 'c#', 'javascript', 'html', 'css', 'sql', 'nosql', 
    'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'spring', 'ruby on rails',
    'machine learning', 'deep learning', 'data analysis', 'data science', 'ai', 'nlp',
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'git', 'ci/cd', 'agile', 'scrum',
    'linux', 'bash', 'powershell', 'excel', 'tableau', 'power bi', 'tensorflow', 'pytorch',
    'pandas', 'numpy', 'scikit-learn', 'matplotlib', 'seaborn', 'mongodb', 'postgresql', 'mysql',
    'redis', 'elasticsearch', 'kafka', 'rabbitmq', 'graphql', 'rest api', 'soap', 'microservices',
    'docker', 'kubernetes', 'jenkins', 'travis ci', 'circleci', 'terraform', 'ansible', 'chef', 'puppet',
    'php', 'ruby', 'go', 'rust', 'swift', 'kotlin', 'dart', 'flutter', 'react native'
}

JOB_ROLES = {
    "Data Scientist": ["python", "r", "sql", "machine learning", "deep learning", "data analysis", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "tableau", "power bi"],
    "Web Developer": ["html", "css", "javascript", "react", "angular", "vue", "node.js", "django", "flask", "php", "ruby", "sql", "git"],
    "Software Engineer": ["java", "python", "c++", "c#", "go", "rust", "sql", "git", "docker", "kubernetes", "agile", "microservices"],
    "Data Analyst": ["sql", "excel", "tableau", "power bi", "python", "r", "data analysis"],
    "DevOps Engineer": ["aws", "azure", "gcp", "docker", "kubernetes", "git", "ci/cd", "linux", "bash", "jenkins", "terraform", "ansible"],
    "Mobile Developer": ["swift", "kotlin", "java", "dart", "flutter", "react native", "git", "firebase", "sqlite"]
}

def extract_skills(text):
    text_lower = text.lower()
    found_skills = set()
    
    # Simple keyword matching against known skills
    # Using regex boundary assertions to match exact words/phrases
    for skill in KNOWN_SKILLS:
        # Escape special characters in skill (like C++)
        escaped_skill = re.escape(skill)
        pattern = r'\b' + escaped_skill + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
            
    # Optional: Use spaCy for more complex extraction (e.g., named entities)
    if nlp:
        doc = nlp(text)
        # We could extract ORG or PRODUCT entities, but keyword matching is usually more accurate for skills
        
    return list(found_skills)

def match_job_roles(skills):
    role_scores = {}
    skills_lower = [s.lower() for s in skills]
    
    for role, role_skills in JOB_ROLES.items():
        matched = set(skills_lower).intersection(set(role_skills))
        score = len(matched)
        if score > 0:
            role_scores[role] = score
            
    # Sort roles by score descending
    sorted_roles = sorted(role_scores.items(), key=lambda x: x[1], reverse=True)
    return [role[0] for role in sorted_roles][:3] # Return top 3 roles

def calculate_score(skills, text_length):
    # Base score on number of skills found and text length (proxy for detail)
    score = 0
    
    # Every skill is worth 5 points, max 50 points from skills
    skill_score = min(len(skills) * 5, 50)
    score += skill_score
    
    # Text length score: up to 50 points
    # Assume 1500-3000 chars is an ideal 1 pager
    if text_length > 1000:
        score += 30
    elif text_length > 500:
        score += 15
        
    # Bonus for structure keywords
    return min(score + 10, 100) # Give them a slight bump, max 100

def get_suggestions(skills, matched_roles):
    suggestions = []
    
    skills_lower = [s.lower() for s in skills]
    
    if len(skills) < 5:
        suggestions.append("Your resume lists very few technical skills. Consider adding more relevant keywords.")
        
    # Suggest specific missing skills based on the top matched role
    if matched_roles:
        top_role = matched_roles[0]
        role_skills = JOB_ROLES[top_role]
        missing = set(role_skills) - set(skills_lower)
        if missing:
            suggestions.append(f"For a {top_role} role, consider adding missing skills like: {', '.join(list(missing)[:3])}.")
            
    return suggestions

def analyze_resume(text):
    if not text.strip():
        return {
            "skills": [],
            "roles": [],
            "score": 0,
            "suggestions": ["Could not extract meaningful text from the resume."]
        }
        
    skills = extract_skills(text)
    roles = match_job_roles(skills)
    score = calculate_score(skills, len(text))
    suggestions = get_suggestions(skills, roles)
    
    # Clean up display of skills (capitalize properly if needed)
    display_skills = [s.title() if len(s)>3 else s.upper() for s in skills]
    
    return {
        "skills": display_skills,
        "roles": roles,
        "score": score,
        "suggestions": suggestions
    }
