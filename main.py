from controller import run_search_test
from view import display_results, save_to_csv

if __name__ == "__main__":
    print(">>>โปรแกรมเริ่มทำงาน<<<")
    results = run_search_test()
    display_results(results)
    save_to_csv(results)
    print(">>>บันทึกผลลัพธ์ลง<<<")
