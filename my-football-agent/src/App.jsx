import { useState, useEffect } from "react";
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
import './index.css'

function App() {
  const [teams, setTeams] = useState([]);

  // --- Version 1: spelled out with .then() (JavaScript Promises) ---
  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/teams")
      .then(function (response) {
        return response.json();
      })
      .then(function (data) {
        setTeams(data.teams);
      });
  }, [setTeams]);

  // --- Version 2: shortcut with async/await (same result) ---
  // useEffect(() => {
  //   const loadTeams = async () => {
  //     const res = await fetch("http://127.0.0.1:8000/api/teams");
  //     const data = await res.json();
  //     setTeams(data.teams);
  //   };
  //   loadTeams();
  // }, []);

  return (
      
    <div className="app">
      <header className="header">
        <h1>⚽ My Football Agent</h1>
        <p>Premier League match predictions</p>
      </header>

      <ul className="team-list">
        {teams.map((team) => (
          <li key={team} className="team-card">
            <span className="badge">{team[0]}</span>
            {team}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App
