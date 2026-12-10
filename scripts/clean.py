
import json
import re
from pathlib import Path

# 找到專案資料夾
BASE_DIR = Path(__file__).resolve().parent.parent

# 讀取原始人口資料
raw_file = BASE_DIR / "data" / "raw.txt"

with open(raw_file, "r", encoding="utf-8") as f:
    raw_text = f.read()

# 清理並取得人口資料
population_data = []

for line in raw_text.splitlines():
    match = re.match(r"(\d{4}):\s*(\d+)", line)

    if match:
        year = int(match.group(1))
        population = int(match.group(2))

        population_data.append({
            "year": year,
            "population": population,
            "period": "projection"
        })

# 排序年份
population_data.sort(key=lambda x: x["year"])

# 計算統計數據
values = [item["population"] for item in population_data]

average = sum(values) / len(values)

growth_rate = (
    (values[-1] - values[0]) / values[0]
) * 100

years = population_data[-1]["year"] - population_data[0]["year"]

cagr = (
    (values[-1] / values[0]) ** (1 / years) - 1
) * 100

# 建立結果
cleaned_data = {
    "title": "Global Population Analysis",
    "source": "UN World Population Prospects 2024",
    "population": population_data,
    "statistics": {
        "average": average,
        "growth_rate": growth_rate,
        "cagr": cagr
    }
}

# 輸出 JSON
output_file = BASE_DIR / "data" / "cleaned.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(cleaned_data, f, ensure_ascii=False, indent=4)

print("人口資料清理完成！")
print(f"平均人口：{average:,.0f}")
print(f"總成長率：{growth_rate:.2f}%")
print(f"CAGR：{cagr:.4f}%")
print("cleaned.json 已更新！")
