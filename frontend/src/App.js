import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [stats, setStats] = useState({
    totalVisits: 0,
    visitors: []
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const API_BASE_URL = 'http://localhost:5000';

  // 记录访问
  const recordVisit = async () => {
    try {
      await fetch(`${API_BASE_URL}/api/visit`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        }
      });
    } catch (err) {
      console.error('记录访问失败:', err);
    }
  };

  // 获取统计数据
  const fetchStats = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/stats`);
      const data = await response.json();
      
      if (data.success) {
        setStats({
          totalVisits: data.total_visits,
          visitors: data.visitors
        });
      } else {
        setError('获取数据失败');
      }
    } catch (err) {
      setError('无法连接到服务器,请确保后端服务已启动');
      console.error('获取统计失败:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    // 页面加载时记录访问并获取统计
    const initPage = async () => {
      await recordVisit();
      await fetchStats();
    };
    
    initPage();
    
    // 每30秒刷新一次数据
    const interval = setInterval(fetchStats, 30000);
    
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <div className="App">
        <div className="loading">加载中...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="App">
        <div className="error">
          <h2>❌ 错误</h2>
          <p>{error}</p>
          <button onClick={() => window.location.reload()}>重新加载</button>
        </div>
      </div>
    );
  }

  return (
    <div className="App">
      <header className="App-header">
        <h1>🎉 无聊的网页</h1>
        <p className="subtitle">记录每一位访客的足迹</p>
      </header>

      <main className="content">
        <div className="stats-card">
          <div className="total-visits">
            <h2>总访问人数</h2>
            <div className="count">{stats.totalVisits}</div>
            <p className="hint">每次刷新页面都会记录哦 👀</p>
          </div>
        </div>

        <div className="visitors-section">
          <h2>访客记录</h2>
          <div className="table-container">
            <table className="visitors-table">
              <thead>
                <tr>
                  <th>序号</th>
                  <th>IP 地址</th>
                  <th>访问时间</th>
                  <th>浏览器</th>
                  <th>操作系统</th>
                </tr>
              </thead>
              <tbody>
                {stats.visitors.length === 0 ? (
                  <tr>
                    <td colSpan="5" className="no-data">暂无访客记录</td>
                  </tr>
                ) : (
                  stats.visitors.map((visitor, index) => (
                    <tr key={visitor.id}>
                      <td>{index + 1}</td>
                      <td className="ip">{visitor.ip}</td>
                      <td className="time">{visitor.time}</td>
                      <td className="browser">{visitor.browser}</td>
                      <td className="os">{visitor.os}</td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>
        </div>

        <div className="refresh-hint">
          <button onClick={fetchStats} className="refresh-btn">
            🔄 刷新数据
          </button>
          <span className="auto-refresh">数据每30秒自动刷新</span>
        </div>
      </main>

      <footer className="footer">
        <p>React + Flask + SQLite 学习项目</p>
      </footer>
    </div>
  );
}

export default App;
