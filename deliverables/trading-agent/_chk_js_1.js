
var DATA = {"dates": ["2026-08-21", "2026-08-24", "2026-08-25", "2026-08-26", "2026-08-27", "2026-08-28", "2026-08-31", "2026-09-01", "2026-09-02", "2026-09-03", "2026-09-04", "2026-09-07", "2026-09-08", "2026-09-09", "2026-09-10", "2026-09-11", "2026-09-14", "2026-09-15", "2026-09-16", "2026-09-17", "2026-09-18", "2026-09-21", "2026-09-22", "2026-09-23", "2026-09-24", "2026-09-28", "2026-09-29", "2026-09-30", "2026-10-08", "2026-10-09", "2026-10-12", "2026-10-13", "2026-10-14", "2026-10-15", "2026-10-16", "2026-10-19", "2026-10-20", "2026-10-21", "2026-10-22", "2026-10-23", "2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29", "2026-10-30", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20"], "closes": [10.94, 10.91, 10.93, 10.75, 10.82, 10.97, 11.16, 11.17, 11.0, 10.95, 10.91, 10.76, 11.04, 11.06, 11.01, 10.98, 10.78, 10.85, 10.81, 10.62, 10.56, 10.67, 10.79, 10.71, 10.95, 11.19, 11.12, 11.21, 11.59, 11.6, 11.9, 12.25, 12.55, 12.59, 12.76, 12.7, 12.85, 12.56, 12.7, 12.75, 13.38, 13.2, 13.26, 13.69, 13.84, 14.02, 14.0, 13.62, 12.54, 12.7, 12.62, 11.82, 11.92, 12.03, 12.39, 12.47, 12.4, 12.57, 12.63, 13.22], "sma20": [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 10.921, 10.902, 10.89, 10.883, 10.881, 10.8875, 10.8985, 10.8965, 10.8985, 10.928, 10.9605, 11.01, 11.0845, 11.16, 11.2365, 11.324, 11.41, 11.5135, 11.599, 11.6935, 11.8, 11.941, 12.0675, 12.191, 12.34, 12.4845, 12.626, 12.77, 12.8905, 12.938, 12.993, 13.029, 13.0075, 12.976, 12.948, 12.9295, 12.918, 12.8955, 12.896, 12.8925, 12.916], "sma60": [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 11.879]};
var DEBATE = {"labels": ["分红历史与派现", "盈利与DPS增长", "估值与股息率", "现金流与ROE", "油价周期", "技术趋势", "资金与情绪", "ESG与催化"], "bull": [9, 9, 8, 7, 7, 6, 5, 4], "bear": [4, 9, 8, 6, 9, 6, 5, 3]};
Chart.defaults.font.family = "-apple-system,'Segoe UI','Microsoft YaHei',sans-serif";
Chart.defaults.color = "#64748b";

new Chart(document.getElementById('scoreRadar'), {
  type: 'radar',
  data: {
    labels: ['技术面','基本面','新闻面','情绪面','风险面(安全度)'],
    datasets: [{ label: '中国石油 五维评分', data: [7.0, 7.8, 7.5, 6.5, 6.0],
      backgroundColor: 'rgba(229,72,77,0.18)', borderColor: '#e5484d', borderWidth: 2, pointBackgroundColor: '#e5484d' }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('riskRadar'), {
  type: 'radar',
  data: {
    labels: ['激进派','保守派','中性派'],
    datasets: [{ label: '风险评分(越高风险越高)', data: [2.0, 7.0, 3.0],
      backgroundColor: 'rgba(18,165,148,0.18)', borderColor: '#12a594', borderWidth: 2, pointBackgroundColor: '#12a594' }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: DATA.dates,
    datasets: [
      { label: '收盘价', data: DATA.closes, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.05)', borderWidth: 1.7, pointRadius: 0, tension: 0.12, fill: true },
      { label: 'SMA20', data: DATA.sma20, borderColor: '#e5484d', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: 'SMA60', data: DATA.sma60, borderColor: '#3b82f6', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: '目标/压力 14.02', data: DATA.closes.map(function(){return 14.02;}), borderColor: '#16a34a', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false },
      { label: '建仓触发 11.30', data: DATA.closes.map(function(){return 11.30;}), borderColor: '#f59e0b', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false },
      { label: '灾难地板 10.30', data: DATA.closes.map(function(){return 10.30;}), borderColor: '#dc2626', borderDash: [6,4], borderWidth: 1.2, pointRadius: 0, fill: false }
    ]
  },
  options: { responsive: true, maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { min: 10.0, max: 14.5, grid: { color: '#eef0f4' } }, x: { ticks: { maxTicksLimit: 8 } } },
    plugins: { legend: { position: 'top' } } }
});

new Chart(document.getElementById('debateChart'), {
  type: 'bar',
  data: {
    labels: DEBATE.labels,
    datasets: [
      { label: '多头权重', data: DEBATE.bull, backgroundColor: '#e5484d' },
      { label: '空头权重', data: DEBATE.bear, backgroundColor: '#12a594' }
    ]
  },
  options: { indexAxis: 'y', responsive: true, maintainAspectRatio: false,
    scales: { x: { min: 0, max: 10 } }, plugins: { legend: { position: 'top' } } }
});
