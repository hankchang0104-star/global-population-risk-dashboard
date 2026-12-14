
fetch("data/cleaned.json")
    .then(response => {
        if (!response.ok) {
            throw new Error("資料讀取失敗");
        }
        return response.json();
    })
    .then(data => {
        const container = document.getElementById("population-data");

        let html = "";

        data.population.forEach(item => {
            html += `
                <h3>${item.year} 年</h3>
                <p>全球人口：${(item.population / 100000000).toFixed(2)} 億人</p>
                <progress value="${item.population}" max="11000000000"></progress>
            `;
        });

        html += `
            <hr>
            <h3>人口統計分析</h3>
            <p>平均人口：${(data.statistics.average / 100000000).toFixed(2)} 億人</p>
            <p>總成長率：${data.statistics.growth_rate.toFixed(2)}%</p>
            <p>CAGR：${data.statistics.cagr.toFixed(4)}%</p>
            <p>資料來源：${data.source}</p>
        `;

        container.innerHTML = html;
    })
    .catch(error => {
        document.getElementById("population-data").textContent =
            "人口資料載入失敗";
        console.error(error);
    });
