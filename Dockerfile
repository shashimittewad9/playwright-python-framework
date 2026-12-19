# Official Playwright image: Python, browsers and OS libraries already installed
FROM mcr.microsoft.com/playwright/python:v1.66.1-noble

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

ENV ENV=qa
CMD ["pytest", "-n", "auto", "--browser", "chromium"]
