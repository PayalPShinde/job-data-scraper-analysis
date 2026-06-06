import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

URL = "https://example.com/jobs?q=data+analyst"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_jobs(pages=3):
    jobs_list = []

    for page in range(pages):
        print(f"Scraping page {page+1}")

        response = requests.get(URL + f"&page={page}", headers=HEADERS)
        soup = BeautifulSoup(response.text, "html.parser")

        jobs = soup.find_all("div", class_="job-card")

        for job in jobs:
            try:
                title = job.find("h2").text.strip()
                company = job.find("h3").text.strip()
                location = job.find("span", class_="location").text.strip()
                skills = job.find("p", class_="skills").text.strip()

                jobs_list.append([title, company, location, skills])
            except:
                continue

        time.sleep(2)

    df = pd.DataFrame(jobs_list, columns=["Title", "Company", "Location", "Skills"])
    df.to_csv("data.csv", index=False)

    print("Data scraping completed!")

if __name__ == "__main__":
    scrape_jobs()