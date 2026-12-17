
Chart.defaults.font.family = '-apple-system, PingFang SC, Microsoft YaHei, sans-serif';
Chart.defaults.color = '#4b5563';

// 1) 五维雷达（本期 vs 上期）
new Chart(document.getElementById('radarChart'), {
  type: 'radar',
  data: {
    labels: ['技术面', '基本面', '新闻面', '情绪面', '风险可控性'],
    datasets: [
      { label: '本次(11-05)', data: [6.5, 7.2, 7.2, 6.4, 6.0], backgroundColor: 'rgba(25,118,210,0.18)', borderColor: '#1976d2', pointBackgroundColor: '#1976d2', borderWidth: 2 },
      { label: '上次(09-25)', data: [7.0, 7.5, 7.0, 5.5, 5.5], backgroundColor: 'rgba(230,81,0,0.12)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 1.5, borderDash: [5,3] }
    ]
  },
  options: {
    responsive: true,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { position: 'bottom' } }
  }
});

// 2) 价格走势
var dates = ["08-06", "08-07", "08-10", "08-11", "08-12", "08-13", "08-14", "08-17", "08-18", "08-19", "08-20", "08-21", "08-24", "08-25", "08-26", "08-27", "08-28", "08-31", "09-01", "09-02", "09-03", "09-04", "09-07", "09-08", "09-09", "09-10", "09-11", "09-14", "09-15", "09-16", "09-17", "09-18", "09-21", "09-22", "09-23", "09-24", "09-28", "09-29", "09-30", "10-08", "10-09", "10-12", "10-13", "10-14", "10-15", "10-16", "10-19", "10-20", "10-21", "10-22", "10-23", "10-26", "10-27", "10-28", "10-29", "10-30", "11-02", "11-03", "11-04", "11-05"];
var prices = [93.94,92.99,94.19,93.91,93.71,93.6,95.2,93.51,93.23,94.66,94.19,93.74,95.02,96.35,95.94,95.53,95.35,96.54,97.38,98.29,98.02,97.79,96.19,95.19,94.6,94.66,95.21,95.65,95.28,94.43,94.39,94.12,93.5,93.94,93.89,94.94,95.2,94.85,95.8,97.96,97.98,99.31,99.37,100.49,101.5,101.4,102.42,101.77,96.59,99.0,99.14,101.3,100.7,99.38,101.47,102.13,102.84,103.71,101.2,100.24];
var sma20 = [null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,94.8635,95.0675,95.3075,95.4075,95.4715,95.516,95.569,95.5695,95.6765,95.779,95.7675,95.7775,95.7965,95.7205,95.6,95.4975,95.468,95.4605,95.376,95.297,95.2805,95.2785,95.3545,95.5135,95.7785,96.1235,96.4605,96.821,97.127,97.1925,97.421,97.6585,98.0175,98.3775,98.6495,99.0285,99.388,99.77,100.213,100.483,100.597];
var sma60 = [null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,96.9137];
var n = prices.length;
var refSell = [102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5,102.5];
var refStop = [96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0,96.0];
var refBuy = [94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0,94.0];
new Chart(document.getElementById('priceChart'), {
  type: 'line',
  data: {
    labels: dates,
    datasets: [
      { label: '收盘价', data: prices, borderColor: '#1f2937', backgroundColor: 'rgba(31,41,55,0.06)', borderWidth: 2, pointRadius: 0, fill: false, order: 1 },
      { label: 'SMA20 (100.60)', data: sma20, borderColor: '#e07b00', borderWidth: 1.5, pointRadius: 0, borderDash: [6,3], fill: false, order: 2 },
      { label: 'SMA60 (96.91)', data: sma60, borderColor: '#7c3aed', borderWidth: 1.5, pointRadius: 0, borderDash: [2,3], fill: false, order: 3 },
      { label: '兑现 102.5', data: refSell, borderColor: 'rgba(198,40,40,0.7)', borderWidth: 1, pointRadius: 0, borderDash: [10,5], fill: false, order: 4 },
      { label: '确认止损 96', data: refStop, borderColor: 'rgba(27,127,77,0.85)', borderWidth: 1.2, pointRadius: 0, borderDash: [4,4], fill: false, order: 5 },
      { label: '回补 94', data: refBuy, borderColor: 'rgba(27,127,77,0.4)', borderWidth: 1, pointRadius: 0, borderDash: [4,4], fill: false, order: 6 }
    ]
  },
  options: {
    responsive: true,
    interaction: { mode: 'index', intersect: false },
    scales: { y: { suggestedMin: 90, suggestedMax: 106 }, x: { ticks: { maxTicksLimit: 12, maxRotation: 0 } } },
    plugins: { legend: { position: 'bottom', labels: { boxWidth: 14, font: { size: 11 } } } }
  }
});

// 3) 多空论点对比
new Chart(document.getElementById('bullbearChart'), {
  type: 'bar',
  data: {
    labels: ['股息利差3.1pct(多)', 'FCF+86.6%(多)', '算力第二曲线(多)', '筹码集中+北向(多)', '低利率顺风(多)', '政策受损最小(多)',
             '营收归母降幅扩大(空)', 'DPS转负(空)', 'FCF覆盖薄(空)', '估值中高位+AH(空)', '险资减持+主力流出(空)', '政策双重压制(空)', '技术追高盈亏比差(空)'],
    datasets: [
      { label: '多头论点权重', data: [6, 8, 6, 7, 8, 5, null, null, null, null, null, null, null], backgroundColor: '#c62828', borderRadius: 3 },
      { label: '空头论点权重', data: [null, null, null, null, null, null, 6, 8, 7, 7, 5, 5, 6], backgroundColor: '#1b7f4d', borderRadius: 3 }
    ]
  },
  options: {
    indexAxis: 'y',
    responsive: true,
    scales: { x: { min: 0, max: 10, title: { display: true, text: '研究主管裁定权重（1-10）' } } },
    plugins: { legend: { position: 'bottom' },
      tooltip: { callbacks: { label: function(ctx) { return (ctx.raw == null) ? null : ctx.dataset.label + ': ' + ctx.raw; } } } }
  }
});

// 4) 风险评估三角
new Chart(document.getElementById('riskChart'), {
  type: 'radar',
  data: {
    labels: ['激进派', '中性派', '保守派'],
    datasets: [
      { label: '风险评分（0-10，10=最高）', data: [7.0, 5.5, 7.0], backgroundColor: 'rgba(230,81,0,0.16)', borderColor: '#e65100', pointBackgroundColor: '#e65100', borderWidth: 2 },
      { label: '最终采信权重（%÷10）', data: [1.5, 4.5, 4.0], backgroundColor: 'rgba(27,94,160,0.14)', borderColor: '#1b5ea0', pointBackgroundColor: '#1b5ea0', borderWidth: 2 }
    ]
  },
  options: {
    responsive: true,
    scales: { r: { min: 0, max: 10, ticks: { stepSize: 2 } } },
    plugins: { legend: { position: 'bottom' } }
  }
});
