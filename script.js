// script.js

// 定義顏色 ID 對應的實際名稱與顏色 (進階寫法：建立對照表)
const colorMap = {
    "1": { name: "自我學習", color: "#a4bdfc" },
    "2": { name: "生理需求", color: "#7cb342" },
    "3": { name: "社團", color: "#8e24aa" },
    "4": { name: "雜事", color: "#ff887c" },
    "5": { name: "活動", color: "#fbc02d" },
    "6": { name: "重要", color: "#ffb878" },
    "7": { name: "睡眠", color: "#46d6db" },
    "8": { name: "工作", color: "#e1e1e1" },
    "9": { name: "休閒", color: "#5484ed" },
    "10": { name: "運動", color: "#51b886" },
    "11": { name: "課程", color: "#dbadff" },
    "default": { name: "交通/通勤", color: "#f5f5dc" }
};

async function renderDashboard() {
    try {
        // 1. 抓取資料
        const response = await fetch(`data.json?t=${new Date().getTime()}`);
        const data = await response.json();

        // 2. 準備圖表需要的 Labels 和 Data
        const labels = Object.keys(data).map(key => colorMap[key] ? colorMap[key].name : `顏色 ${key}`);
        const values = Object.values(data);
        const colors = Object.keys(data).map(key => colorMap[key] ? colorMap[key].color : '#cccccc');

        // 3. 繪製圖表
        const ctx = document.getElementById('myChart').getContext('2d');
        new Chart(ctx, {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    data: values,
                    backgroundColor: colors
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                let value = context.parsed;
                                let total = context.dataset.data.reduce((a, b) => a + b, 0);
                                let percentage = ((value / total) * 100).toFixed(1);
                                return `時長: ${value} 小時 (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });

        // 4. 更新wokr-life balance統計
        calculateBalance(data);

    } catch (error) {
        console.error('資料讀取或繪圖出錯:', error);
    }
}

function calculateBalance(data) {
    const groups = {
        life: ['2', '4', '7', '10', 'default'],
        relax: ['3', '5', '9'],
        work: ['1', '6', '8', '11']
    };

    let totals = { life: 0, relax: 0, work: 0 };
    let grandTotal = 0;

    Object.keys(data).forEach(id => {
        let mins = data[id];
        grandTotal += mins;
        if (groups.life.includes(id)) totals.life += mins;
        else if (groups.relax.includes(id)) totals.relax += mins;
        else if (groups.work.includes(id)) totals.work += mins;
    });

    const statsContent = document.getElementById('stats-content');
    statsContent.innerHTML = `
        <div class="stat-item"><span class="stat-label">🌿 Life</span> ${((totals.life/grandTotal)*100).toFixed(1)}%</div>
        <div class="stat-item"><span class="stat-label">✨ Relax</span> ${((totals.relax/grandTotal)*100).toFixed(1)}%</div>
        <div class="stat-item"><span class="stat-label">📋 Work</span> ${((totals.work/grandTotal)*100).toFixed(1)}%</div>
    `;
}

function sendHeartbeat() {
    fetch('/heartbeat', { method: 'POST' })
        .catch(err => console.log("伺服器已停止"));
}
setInterval(sendHeartbeat, 2000);

// 執行函式
renderDashboard();