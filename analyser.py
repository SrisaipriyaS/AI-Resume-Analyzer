def analyze_resume(resume_text, job_desc):

    resume_words = resume_text.lower().split()
    jd_words = job_desc.lower().split()

    resume_set = set(resume_words)
    jd_set = set(jd_words)

    matched = resume_set.intersection(jd_set)
    missing = jd_set - resume_set

    if len(jd_set) == 0:
        score = 0
    else:
        score = int((len(matched) / len(jd_set)) * 100)

    suggestions = []

    if score < 40:
        suggestions.append("Your resume needs significant improvement.")
    elif score < 70:
        suggestions.append("Your resume matches some requirements but can be improved.")
    else:
        suggestions.append("Your resume is well aligned with the job description.")

    suggestions.append("Try adding more relevant skills from the job description.")

    return score, list(matched), list(missing), suggestions