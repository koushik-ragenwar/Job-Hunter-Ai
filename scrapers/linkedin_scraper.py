from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def scrape_linkedin_jobs():
    driver = webdriver.Chrome()

    driver.get("https://www.linkedin.com/jobs/search/?keywords=Python%20Sdet&location=Pune&geoId=112419263&distance=50&f_TPR=&position=1&pageNum=0")

    jobs = []

    time.sleep(5)

    job_cards = driver.find_elements(By.CLASS_NAME, "job-card-container")

    for card in job_cards:
        title = card.find_element(By.CLASS_NAME, "job-card-list__title").text
        company = card.find_element(By.CLASS_NAME, "job-card-container__company-name").text
        location = card.find_element(By.CLASS_NAME, "job-card-container__metadata-item").text

        jobs.append({
            "title": title,
            "company": company,
            "location": location
        })

    driver.quit()

    return jobs