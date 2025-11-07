import React from 'react';
import Dashboard from './components/Dashboard';
import './styles/App.css';
import { Instagram } from 'lucide-react';

function App() {
  return (
    <div className="app">
      <header className="header">
        <h1>
          <Instagram size={40} style={{ verticalAlign: 'middle', marginRight: '10px' }} />
          Instagram Analytics Dashboard
        </h1>
        <p>Track your Instagram performance with beautiful insights</p>
      </header>
      <Dashboard />
    </div>
  );
}

export default App;
