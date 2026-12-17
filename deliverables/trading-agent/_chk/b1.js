
var DATA = {"dates": ["2026-08-10", "2026-08-11", "2026-08-12", "2026-08-13", "2026-08-14", "2026-08-17", "2026-08-18", "2026-08-19", "2026-08-20", "2026-08-21", "2026-08-24", "2026-08-25", "2026-08-26", "2026-08-27", "2026-08-28", "2026-08-31", "2026-09-01", "2026-09-02", "2026-09-03", "2026-09-04", "2026-09-07", "2026-09-08", "2026-09-09", "2026-09-10", "2026-09-11", "2026-09-14", "2026-09-15", "2026-09-16", "2026-09-17", "2026-09-18", "2026-09-21", "2026-09-22", "2026-09-23", "2026-09-24", "2026-09-28", "2026-09-29", "2026-09-30", "2026-10-09", "2026-10-12", "2026-10-13", "2026-10-14", "2026-10-15", "2026-10-16", "2026-10-19", "2026-10-20", "2026-10-21", "2026-10-22", "2026-10-23", "2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29", "2026-10-30", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17", "2026-11-18"], "closes": [21.97, 21.62, 21.45, 21.34, 21.16, 21.59, 22.27, 22.31, 22.69, 22.64, 22.97, 23.14, 22.7, 22.5, 22.5, 23.72, 24.37, 23.73, 23.56, 23.57, 22.99, 23.05, 23.23, 23.34, 23.14, 22.68, 23.01, 23.03, 22.98, 22.89, 22.89, 22.71, 22.61, 23.06, 23.92, 24.2, 23.98, 24.43, 24.7, 25.24, 26.05, 24.65, 24.63, 25.16, 25.14, 24.62, 23.6, 23.47, 23.95, 24.25, 24.02, 24.15, 25.09, 25.36, 25.29, 25.06, 24.89, 25.35, 25.66, 25.07, 25.08, 25.28, 25.69, 26.72, 26.61, 27.03], "sma20": [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 22.59, 22.641, 22.7125, 22.8015, 22.9015, 23.0005, 23.055, 23.092, 23.128, 23.1425, 23.155, 23.151, 23.1295, 23.125, 23.153, 23.224, 23.248, 23.2285, 23.2635, 23.3205, 23.404, 23.557, 23.637, 23.707, 23.798, 23.898, 23.995, 24.0245, 24.0465, 24.095, 24.163, 24.2195, 24.2915, 24.4155, 24.5305, 24.599, 24.642, 24.6875, 24.7335, 24.7815, 24.773, 24.7245, 24.756, 24.809, 24.887, 24.9605, 25.081], "sma60": [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 23.589, 23.6408, 23.7018, 23.7725, 23.8622, 23.953, 24.0437]};
var DEBATE = {"labels": ["分红可持续性", "现金流与杠杆", "估值性价比", "机构观点", "关税与宏观", "护城河与海外成长", "技术趋势与量价", "资金与筹码结构"], "bull": [10, 9, 6, 8, 8, 7, 7, 6], "bear": [4, 5, 9, 6, 6, 5, 7, 7]};
Chart.defaults.font.family = "-apple-system,'Segoe UI','Microsoft YaHei',sans-serif";
Chart.defaults.color = "#64748b";

new Chart(document.getElementById('scoreRadar'), {
  type: 'radar',
  data: {
    labels: ['技术面','基本面','新闻面','情绪面','风险面(安全度)'],
    datasets: [{
      label: '招商港口 五维评分',
      data: [7.5, 7.0, 7.5, 7.0, 5.0],
      backgroundColor: 'rgba(229,72,77,0.18)',
      borderColor: '#e5484d',
      borderWidth: 2,
      pointBackgroundColor: '#e5484d'
    }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('riskRadar'), {
  type: 'radar',
  data: {
    labels: ['激进派','保守派','中性派'],
    datasets: [{
      label: '执行风险评分(越高风险越高)',
      data: [4.0, 5.0, 5.0],
      backgroundColor: 'rgba(18,165,148,0.18)',
      borderColor: '#12a594',
      borderWidth: 2,
      pointBackgroundColor: '#12a594'
    }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: DATA.dates,
    datasets: [
      { label: '收盘价', data: DATA.closes, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 1.6, pointRadius: 0, tension: 0.15, fill: true },
      { label: 'SMA20', data: DATA.sma20, borderColor: '#e5484d', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: 'SMA60', data: DATA.sma60, borderColor: '#3b82f6', borderWidth: 1.4, pointRadius: 0, tension: 0.2 }
    ]
  },
  options: { responsive: true, maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    scales: {
      y: { min: 21, max: 32.5,
        grid: { color: '#eef0f4' } },
      x: { ticks: { maxTicksLimit: 8 } }
    },
    plugins: { legend: { position: 'top' },
      annotation: {} } }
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
    scales: { x: { min: 0, max: 10 } },
    plugins: { legend: { position: 'top' } } }
});
