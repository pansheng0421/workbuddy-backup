
var DATA = {"dates": ["2026-08-20", "2026-08-21", "2026-08-24", "2026-08-25", "2026-08-26", "2026-08-27", "2026-08-28", "2026-08-31", "2026-09-01", "2026-09-02", "2026-09-03", "2026-09-04", "2026-09-07", "2026-09-08", "2026-09-09", "2026-09-10", "2026-09-11", "2026-09-14", "2026-09-15", "2026-09-16", "2026-09-17", "2026-09-18", "2026-09-21", "2026-09-22", "2026-09-23", "2026-09-24", "2026-09-28", "2026-09-29", "2026-09-30", "2026-10-08", "2026-10-09", "2026-10-12", "2026-10-13", "2026-10-14", "2026-10-15", "2026-10-16", "2026-10-19", "2026-10-20", "2026-10-21", "2026-10-22", "2026-10-23", "2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29", "2026-10-30", "2026-11-02", "2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19"], "closes": [3.36, 3.35, 3.4, 3.42, 3.46, 3.41, 3.43, 3.41, 3.47, 3.44, 3.45, 3.44, 3.43, 3.46, 3.52, 3.51, 3.48, 3.49, 3.47, 3.46, 3.51, 3.42, 3.47, 3.42, 3.4, 3.4, 3.43, 3.49, 3.53, 3.59, 3.63, 3.65, 3.65, 3.71, 3.63, 3.59, 3.61, 3.58, 3.58, 3.53, 3.5, 3.55, 3.54, 3.54, 3.54, 3.55, 3.58, 3.59, 3.59, 3.54, 3.56, 3.58, 3.54, 3.52, 3.51, 3.56, 3.65, 3.61, 3.66, 3.63], "sma20": [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 3.443, 3.4505, 3.454, 3.4575, 3.4575, 3.4545, 3.454, 3.454, 3.458, 3.461, 3.4685, 3.4775, 3.488, 3.499, 3.5115, 3.517, 3.521, 3.5275, 3.532, 3.5375, 3.541, 3.5405, 3.547, 3.5505, 3.5565, 3.5635, 3.571, 3.5785, 3.5835, 3.5865, 3.584, 3.5805, 3.577, 3.5715, 3.562, 3.556, 3.5545, 3.5565, 3.558, 3.562, 3.567], "sma60": [null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 3.517]};
var DEBATE = {"labels": ["估值与破净", "分红可持续性", "现金流与财务", "区位与成长", "关税与宏观", "资金与筹码", "技术趋势", "机构与国际化"], "bull": [9, 9, 8, 8, 7, 6, 6, 5], "bear": [7, 8, 7, 6, 6, 6, 6, 5]};
Chart.defaults.font.family = "-apple-system,'Segoe UI','Microsoft YaHei',sans-serif";
Chart.defaults.color = "#64748b";

new Chart(document.getElementById('scoreRadar'), {
  type: 'radar',
  data: {
    labels: ['技术面','基本面','新闻面','情绪面','风险面(安全度)'],
    datasets: [{ label: '宁波港 五维评分', data: [6.5, 6.5, 6.5, 6.0, 5.0],
      backgroundColor: 'rgba(229,72,77,0.18)', borderColor: '#e5484d', borderWidth: 2, pointBackgroundColor: '#e5484d' }]
  },
  options: { responsive: true, maintainAspectRatio: false,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } }, plugins: { legend: { display: false } } }
});

new Chart(document.getElementById('riskRadar'), {
  type: 'radar',
  data: {
    labels: ['激进派','保守派','中性派'],
    datasets: [{ label: '风险评分(越高风险越高)', data: [2.5, 7.0, 4.5],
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
      { label: '收盘价', data: DATA.closes, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 1.6, pointRadius: 0, tension: 0.15, fill: true },
      { label: 'SMA20', data: DATA.sma20, borderColor: '#e5484d', borderWidth: 1.4, pointRadius: 0, tension: 0.2 },
      { label: 'SMA60', data: DATA.sma60, borderColor: '#3b82f6', borderWidth: 1.4, pointRadius: 0, tension: 0.2 }
    ]
  },
  options: { responsive: true, maintainAspectRatio: false,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { min: 3.0, max: 4.5, grid: { color: '#eef0f4' } }, x: { ticks: { maxTicksLimit: 8 } } },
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
