import React from 'react';
import './Dashboard.css';
import ChartRenderer from './ChartRenderer';
import InsightsPanel from './InsightsPanel';

function Dashboard({ data }) {
  const { sql, data: queryData, chart_config, insights } = data;

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h2>📊 Dashboard Results</h2>
        <div className="result-count">
          {queryData.length} record{queryData.length !== 1 ? 's' : ''} found
        </div>
      </div>

      {insights && (
        <div className="insights-section">
          <h3>💡 Key Insights</h3>
          <div className="insights-content">
            {insights.split('\n').map((line, idx) => (
              line.trim() && <p key={idx}>{line}</p>
            ))}
          </div>
        </div>
      )}

      <div className="chart-card">
        <div className="chart-section">
          <ChartRenderer config={chart_config} data={queryData} />
        </div>
        
        <InsightsPanel query={data.query} data={queryData} />
      </div>

      <div className="sql-section">
        <details>
          <summary>🔍 View Generated SQL Query</summary>
          <pre className="sql-code">{sql}</pre>
        </details>
      </div>

      {queryData.length > 0 && (
        <div className="data-preview">
          <details>
            <summary>📋 View Raw Data ({queryData.length} rows)</summary>
            <div className="table-wrapper">
              <table className="data-table">
                <thead>
                  <tr>
                    {Object.keys(queryData[0]).map((key) => (
                      <th key={key}>{key}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {queryData.slice(0, 100).map((row, idx) => (
                    <tr key={idx}>
                      {Object.values(row).map((value, vidx) => (
                        <td key={vidx}>{value}</td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
              {queryData.length > 100 && (
                <p className="table-note">Showing first 100 rows of {queryData.length}</p>
              )}
            </div>
          </details>
        </div>
      )}
    </div>
  );
}

export default Dashboard;
