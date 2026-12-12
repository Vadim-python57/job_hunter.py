import requests
from bs4 import BeautifulSoup
import pandas as pd
import time


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


url = "https://career.habr.com/vacancies?q=python&type=all"

print("Начинаем поиск вакансий на Хабр Карьере...")
response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    
   
    vacancies = soup.find_all("div", class_="vacancy-card__inner")
    
    jobs = []
    for vac in vacancies[:10]: 
        title_tag = vac.find("div", class_="vacancy-card__title")
        title = title_tag.text.strip() if title_tag else "Без названия"
        
        company_tag = vac.find("div", class_="vacancy-card__company-title")
        company = company_tag.text.strip() if company_tag else "Неизвестная компания"
        
        link_tag = vac.find("a", class_="vacancy-card__title-link")
        link = "https://career.habr.com" + link_tag["href"] if link_tag else "Нет ссылки"
        
      
        cover_letter = f"""Здравствуйте!

Меня заинтересовала вакансия "{title}" в компании {company}. 
Я начинающий Python-разработчик. Умею работать с Pandas, Requests и BeautifulSoup. 
Недавно я разработал дашборд для мониторинга цен на маркетплейсах (ссылка на GitHub). 
Готов выполнить тестовое задание, чтобы доказать свои навыки.

С уважением, Вадим."""

        jobs.append({
            "Вакансия": title,
            "Компания": company,
            "Ссылка": link,
            "Сопроводительное письмо": cover_letter
        })
    
   
    df = pd.DataFrame(jobs)
    df.to_excel("Вакансии_с_письмами.xlsx", index=False)
    print(f"✅ Найдено и обработано {len(jobs)} вакансий!")
    print("Файл 'Вакансии_с_письмами.xlsx' сохранен на Рабочем столе.")
    
else:
    print(f"❌ Ошибка доступа. Код: {response.status_code}")