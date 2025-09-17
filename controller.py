import time, random, string, pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from model import SearchResult

def load_search_terms(filename="search_terms.xlsx"):
    df = pd.read_excel(filename)
    terms = df['term'].tolist()
    random.shuffle(terms)
    return terms

def random_made_up_word(length_range=(5,10)):
    length = random.randint(*length_range)
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def prepare_search_terms(filename="search_terms.xlsx", made_up_ratio=0.3):
    terms = load_search_terms(filename)
    num_made_up = int(len(terms) * made_up_ratio)
    made_up_words = [random_made_up_word() for _ in range(num_made_up)]
    combined = terms + made_up_words
    random.shuffle(combined)
    return combined

def run_search_test(num_tests=None, filename="search_terms.xlsx"):
    search_terms = prepare_search_terms(filename)
    if num_tests:
        search_terms = search_terms[:num_tests]

    driver = webdriver.Chrome()
    results = []

    try:
        for term in search_terms:
            driver.get("https://www.livinginsider.com/living_zone/45/Home/Buysell/1/%E0%B9%80%E0%B8%8A%E0%B8%B5%E0%B8%A2%E0%B8%87%E0%B9%83%E0%B8%AB%E0%B8%A1%E0%B9%88.html?srsltid=AfmBOooAul6561qIt3ncQdptOB6bo1yis3a_YSHb-V1vBF1xk5WfSw74")
            time.sleep(random.uniform(1, 2))

            try:
                wait = WebDriverWait(driver, 10)
                search_box = wait.until(EC.presence_of_element_located((By.ID, "searchword-topsite")))
                search_box.click()
                search_box.clear()

                start_time = time.time()
                for char in term:
                    search_box.send_keys(char)

                search_box.send_keys(Keys.RETURN)
                time.sleep(random.uniform(2, 4))  

                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                execution_time = round(time.time() - start_time, 2)

                try:
                    first_result_elem = driver.find_element(By.CSS_SELECTOR, "a.result__a")
                    first_result = first_result_elem.text
                    first_result_url = first_result_elem.get_attribute("href")
                    status = "OK"
                except:
                    first_result = "No result found"
                    first_result_url = "-"
                    status = "NoResult"

                results.append(SearchResult(term, first_result, first_result_url, timestamp, status, f"{execution_time}s"))

            except Exception as e:
                print(f"Error searching '{term}': {e}")

            time.sleep(random.uniform(2, 4)) 
    finally:
        driver.quit()

    return results
