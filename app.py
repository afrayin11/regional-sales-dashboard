# Script ini bergantung pada fmcg-sales-automator sebagai core engine
from fmcg_sales_automator.data_processor import clean_and_filter_data, generate_pivot_summary

def run_daily_dashboard():
    print("Memulai sinkronisasi data lapangan...")
    # Menggunakan library dari repository utama
    raw_data = clean_and_filter_data("daily_report.xlsx", area_code="SAMP-")
    summary = generate_pivot_summary(raw_data)
    
    print("Dashboard Update Selesai. Hasil Pivot:")
    print(summary)

if __name__ == "__main__":
    run_daily_dashboard()
