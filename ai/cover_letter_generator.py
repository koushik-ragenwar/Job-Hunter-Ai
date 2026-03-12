import openai

def generate_cover_letter(job_title, company, description):

    prompt = f"""
    Write a professional cover letter.

    Candidate:
    3.5 years experience SDET

    Skills:
    Python
    Selenium
    Pytest
    API Testing
    Automation Frameworks
    Jenkins
    Docker

    Job Title: {job_title}
    Company: {company}

    Job Description:
    {description}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )

    return response['choices'][0]['message']['content']