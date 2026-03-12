import sqlite3


class JobDatabase:

    def __init__(self, db_name="jobs.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            company TEXT,
            location TEXT,
            experience TEXT,
            cover_letter TEXT,
            hr_name TEXT,
            hr_email TEXT,
            job_url TEXT UNIQUE,
            applied_status TEXT,
            date_scraped TEXT
        )
        """)
        self.conn.commit()

    def insert_job(self, job):
        try:
            self.cursor.execute("""
            INSERT INTO jobs 
            (title, company, location, experience, cover_letter, hr_name, hr_email, job_url, applied_status, date_scraped)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                job["title"],
                job["company"],
                job["location"],
                job["experience"],
                job["cover_letter"],
                job["hr_name"],
                job["hr_email"],
                job["job_url"],
                job["applied_status"],
                job["date_scraped"]
            ))

            self.conn.commit()

        except sqlite3.IntegrityError:
            print("Duplicate job skipped:", job["job_url"])

    def get_all_jobs(self):
        self.cursor.execute("SELECT * FROM jobs")
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()


if __name__ == "__main__":
    db = JobDatabase()

    sample_job = {
        "title": "Python SDET",
        "company": "Amazon",
        "location": "Bangalore",
        "experience": "3-5 years",
        "cover_letter": "Sample cover letter",
        "hr_name": "Rahul Sharma",
        "hr_email": "rahul@amazon.com",
        "job_url": "https://linkedin.com/job/sample",
        "applied_status": "No",
        "date_scraped": "2026-03-12"
    }

    db.insert_job(sample_job)

    jobs = db.get_all_jobs()
    print(jobs)

    db.close()