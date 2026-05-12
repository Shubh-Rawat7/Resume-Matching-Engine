import math
from collections import defaultdict

# SKILL_ALIASES mapping - Exactly as provided
SKILL_ALIASES = {
    # Languages
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    
    # ML / Data
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    
    # Web - Frontend
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    
    # Web - Backend
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    
    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    
    # Mobile
    "android": "android",
    "firebase": "firebase",
    
    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    
    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

# Resume Dataset
RESUMES = {
    "01": {"name": "Arjun Sharma", "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    "02": {"name": "Priya Nair", "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    "03": {"name": "Rahul Gupta", "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    "04": {"name": "Sneha Patel", "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    "05": {"name": "Vikram Singh", "skills": "C++, Algoritms, Data Structure, competitive programming, python"},
    "06": {"name": "Ananya Krishnan", "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    "07": {"name": "Karan Mehta", "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    "08": {"name": "Deepika Rao", "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    "09": {"name": "Aditya Kumar", "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    "10": {"name": "Meera Iyer", "skills": "python, R, statistics, ML, regression, clustering, Power-BI"},
}

# Job Descriptions
JDS = {
    "JD-1": {
        "company": "Kakao (Seoul)",
        "role": "ML Engineer",
        "required": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization",
        "preferred": "NLP, BERT, Feature Engineering, Statistics"
    },
    "JD-2": {
        "company": "Naver (Seongnam)",
        "role": "Backend Engineer",
        "required": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes",
        "preferred": "REST API, CI/CD, Redis"
    },
    "JD-3": {
        "company": "Line (Seoul)",
        "role": "Frontend Engineer",
        "required": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS",
        "preferred": "Node.js, GraphQL, Redux, Jest, AWS"
    }
}


def normalize_skills(raw_skills_string):
    """
    Normalize raw skill string:
    1. Split on commas
    2. Lowercase tokens
    3. Match multi-word phrases before single tokens
    4. Apply SKILL_ALIASES
    5. Discard unknown tokens
    """
    if not raw_skills_string:
        return []
    
    # Split on commas and strip whitespace
    tokens = [token.strip() for token in raw_skills_string.split(",")]
    
    normalized = []
    
    for token in tokens:
        # Convert to lowercase
        token_lower = token.lower()
        
        # Try to match in SKILL_ALIASES (exact match)
        if token_lower in SKILL_ALIASES:
            normalized.append(SKILL_ALIASES[token_lower])
        else:
            # Try to match as a multi-word phrase by checking all alias keys
            # This handles cases where the input might be a variant
            found = False
            for key in SKILL_ALIASES:
                if key == token_lower:
                    normalized.append(SKILL_ALIASES[key])
                    found = True
                    break
            
            # If not found, discard the token
            if not found:
                pass  # Discard unknown tokens
    
    return normalized


def deduplicate_skills(normalized_skills):
    """Remove duplicate canonical skills"""
    return list(dict.fromkeys(normalized_skills))  # Preserve order while removing duplicates


def build_vocabulary(all_resumes):
    """
    Create shared vocabulary from all normalized + deduplicated resume skills.
    Sort alphabetically.
    """
    all_skills = set()
    
    for resume_id, resume_data in all_resumes.items():
        raw_skills = resume_data["skills"]
        normalized = normalize_skills(raw_skills)
        deduplicated = deduplicate_skills(normalized)
        all_skills.update(deduplicated)
    
    vocabulary = sorted(list(all_skills))
    return vocabulary


def compute_tfidf_vectors(all_resumes, vocabulary):
    """
    Compute TF-IDF vectors for each resume.
    TF = 1 / N (after deduplication)
    IDF = ln(10 / df)
    """
    tfidf_vectors = {}
    
    # Step 1: Count document frequency for each skill
    document_frequency = defaultdict(int)
    
    for resume_id, resume_data in all_resumes.items():
        raw_skills = resume_data["skills"]
        normalized = normalize_skills(raw_skills)
        deduplicated = deduplicate_skills(normalized)
        
        # Mark which skills appear in this resume
        for skill in deduplicated:
            document_frequency[skill] += 1
    
    # Step 2: Compute TF-IDF for each resume
    for resume_id, resume_data in all_resumes.items():
        raw_skills = resume_data["skills"]
        normalized = normalize_skills(raw_skills)
        deduplicated = deduplicate_skills(normalized)
        
        # Initialize vector
        vector = [0.0] * len(vocabulary)
        
        # Calculate TF for each skill in this resume
        N = len(deduplicated)  # Total unique skills in resume
        
        for i, vocab_skill in enumerate(vocabulary):
            if vocab_skill in deduplicated:
                # TF = 1 / N
                tf = 1.0 / N if N > 0 else 0.0
                
                # IDF = ln(10 / df)
                df = document_frequency[vocab_skill]
                idf = math.log(10.0 / df) if df > 0 else 0.0
                
                # TF-IDF
                vector[i] = tf * idf
        
        tfidf_vectors[resume_id] = vector
    
    return tfidf_vectors


def build_jd_vectors(jds, vocabulary):
    """
    Create binary vectors for job descriptions.
    For each JD, mark 1 if skill is in required or preferred, 0 otherwise.
    """
    jd_vectors = {}
    
    for jd_id, jd_data in jds.items():
        # Combine required and preferred skills
        all_jd_skills = jd_data["required"] + ", " + jd_data["preferred"]
        
        # Normalize JD skills
        normalized = normalize_skills(all_jd_skills)
        deduplicated = deduplicate_skills(normalized)
        
        # Create binary vector
        vector = [0] * len(vocabulary)
        for i, vocab_skill in enumerate(vocabulary):
            if vocab_skill in deduplicated:
                vector[i] = 1
        
        jd_vectors[jd_id] = vector
    
    return jd_vectors


def compute_cosine_similarity(resume_vector, jd_vector):
    """
    Compute cosine similarity between resume TF-IDF vector and JD binary vector.
    Cosine(A, B) = (A · B) / (|A| × |B|)
    """
    # Dot product
    dot_product = sum(r * j for r, j in zip(resume_vector, jd_vector))
    
    # Euclidean norms
    magnitude_resume = math.sqrt(sum(r * r for r in resume_vector))
    magnitude_jd = math.sqrt(sum(j * j for j in jd_vector))
    
    if magnitude_resume == 0 or magnitude_jd == 0:
        return 0.0
    
    return dot_product / (magnitude_resume * magnitude_jd)


def rank_candidates(tfidf_vectors, jd_vectors, all_resumes, jd_id):
    """
    Rank all resumes for a given JD based on cosine similarity.
    Return top 3 candidates.
    """
    jd_vector = jd_vectors[jd_id]
    
    scores = []
    for resume_id, resume_vector in tfidf_vectors.items():
        similarity = compute_cosine_similarity(resume_vector, jd_vector)
        candidate_name = all_resumes[resume_id]["name"]
        scores.append((similarity, candidate_name, resume_id))
    
    # Sort by similarity (descending), then by name (ascending) for tie-breaking
    scores.sort(key=lambda x: (-x[0], x[1]))
    
    # Return top 3
    return scores[:3]


def format_output(results):
    """Format the output as required"""
    output = []
    
    jd_names = {
        "JD-1": "Kakao (ML Engineer)",
        "JD-2": "Naver (Backend Engineer)",
        "JD-3": "Line (Frontend Engineer)"
    }
    
    for jd_id in ["JD-1", "JD-2", "JD-3"]:
        candidates = results[jd_id]
        output.append(f"{jd_id} — {jd_names[jd_id]}")
        
        # Format candidates with scores rounded to 2 decimal places
        candidate_strings = [f"{name}({score:.2f})" for score, name, _ in candidates]
        output.append(", ".join(candidate_strings))
        output.append("")
    
    return "\n".join(output)


# ============================================================================
# DEBUG FUNCTIONS (merged from debug_output.py)
# ============================================================================

def main():
    """Run the standard Resume Matching Engine"""
    # Step 1: Build vocabulary
    vocabulary = build_vocabulary(RESUMES)
    
    # Step 2: Compute TF-IDF vectors
    tfidf_vectors = compute_tfidf_vectors(RESUMES, vocabulary)
    
    # Step 3: Build JD vectors
    jd_vectors = build_jd_vectors(JDS, vocabulary)
    
    # Step 4: Rank candidates for each JD
    results = {}
    for jd_id in ["JD-1", "JD-2", "JD-3"]:
        top_3 = rank_candidates(tfidf_vectors, jd_vectors, RESUMES, jd_id)
        results[jd_id] = top_3
    
    # Step 5: Output results
    output = format_output(results)
    print(output)
    
    # Save to file
    with open("d:\\Codes\\New folder (2)\\results.txt", "w") as f:
        f.write(output)


if __name__ == "__main__":
    main()
