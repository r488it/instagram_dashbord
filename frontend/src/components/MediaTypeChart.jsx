import React from 'react';
import {
  PieChart,
  Pie,
  Cell,
  ResponsiveContainer,
  Legend,
  Tooltip,
} from 'recharts';

const COLORS = {
  IMAGE: '#2196f3',
  VIDEO: '#e91e63',
  CAROUSEL_ALBUM: '#9c27b0',
};

const MediaTypeChart = ({ distribution }) => {
  const data = Object.entries(distribution || {}).map(([type, count]) => ({
    name: type.replace('_', ' '),
    value: count,
  }));

  return (
    <div className="chart-card">
      <h2>Media Type Distribution</h2>
      <ResponsiveContainer width="100%" height={300}>
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            labelLine={false}
            label={({ name, percent }) =>
              `${name}: ${(percent * 100).toFixed(0)}%`
            }
            outerRadius={80}
            fill="#8884d8"
            dataKey="value"
          >
            {data.map((entry, index) => (
              <Cell
                key={`cell-${index}`}
                fill={COLORS[entry.name.replace(' ', '_')] || '#999'}
              />
            ))}
          </Pie>
          <Tooltip />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
};

export default MediaTypeChart;
