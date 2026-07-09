import React from "react";
import heroImg from "./assets/ev car.png";
import sideImg from "./assets/ev_car1.png";
import platImg from "./assets/ev_car2.png";


const openPrediction1 = () => {
  window.open("http://localhost:8501", "_blank");
};

const openPrediction2 = () => {
  window.open("http://localhost:8502", "_blank");
};

const openPrediction3 = () => {
  window.open("http://localhost:8503", "_blank");
};

const openPrediction4 = () => {
  window.open("http://localhost:8504", "_blank");
};



export default function App() {
  return (
    <div className="body">
      {/* Announcement */}
      <div className="announcement">
        ⚡ Power your EV journey with India’s smartest charging intelligence
      </div>

      {/* Navbar */}
      <div className="logo">⚡ EV Charge Intelligence</div>

      {/* Hero Section */}
      <section className="hero">
        <h1 className="hero h1">
          India’s Smart EV Charging Intelligence Platform
        </h1>
        <div className="hero-image">
          <img
           src={heroImg}
           alt="EV Platform"
           className="w-[90%] max-w-5xl rounded-2xl shadow-2xl"
          />
        </div>
        <div className="buttons-container">
          <button onClick={openPrediction1} className="ev-btn">
           Next Hour
         </button>
        <button onClick={openPrediction2} className="ev-btn">
          Load Monitoring
        </button>
        <button onClick={openPrediction3} className="ev-btn">
          Free vs Busy
        </button>
        <button onClick={openPrediction4} className="ev-btn">
          New Station Planning
        </button>
        </div>

        <p className="hero p">
          Forecast demand, optimize charging load, monitor station availability,
          and plan next-generation EV infrastructure — all in one platform.
        </p>
      </section>

      {/* How it works */}
      <section className="how-section">
        <h2 >How EV Charge Intelligence Works?</h2>
        <p className="how-sub">
          Key intelligence layers behind smart EV infrastructure
        </p>

        <div className="how-grid">
          <div className="how-cards">
            <div className="how-card active">
              <h3 >🔍 Discover & Monitor Stations</h3>
              <p >Track EV stations, energy usage, and availability in real time.</p>
            </div>
            <div className="how-card">
              <h3 >⚡ Optimize Charging Load</h3>
              <p >AI models predict demand and prevent grid stress.</p>
            </div>
            <div className="how-card">
              <h3 >📊 Plan EV Infrastructure</h3>
              <p >Data-driven recommendations for new stations.</p>
            </div>
          </div>
          <div className="hero-image">
          <img
           src={sideImg}
           alt="EV Platform"
           className="w-[90%] max-w-5xl rounded-2xl shadow-2xl"
          />
          </div>
        </div>
      </section>

      {/* Benefits */}
      <section className="benefits-section">
        <h2>Benefits of EV Charge Intelligence</h2>

          <div className="benefit-grid">
            <div className="benefit-card">
              <div className="benefit-icon">⚡</div>
                <h3>Reduced Grid Stress</h3>
                <p>
                    Predictive load management prevents peak-hour overload
                    and ensures grid stability.
                </p>
            </div>

            <div className="benefit-card">
                <div className="benefit-icon">📊</div>
                  <h3>Data-Driven Decisions</h3>
                  <p>
                      AI-powered insights help operators plan charging
                      infrastructure efficiently.
                  </p>
            </div>

              <div className="benefit-card">
                <div className="benefit-icon">⏱️</div>
                  <h3>Faster Charging Experience</h3>
                  <p>
                      Availability predictions reduce waiting time
                      and improve EV user satisfaction.
                  </p>
              </div>

              <div className="benefit-card">
                <div className="benefit-icon">🌱</div>
                  <h3>Sustainable Growth</h3>
                    <p>
                        Optimized energy usage supports sustainable
                        and scalable EV ecosystems.
                    </p>
                </div>
            </div>
      </section>

      <div class="modules-section">
            <h2>Platform Modules</h2>

            <div className="modules-split">
                <div className="hero-image">
                <img
                 src={platImg}
                alt="EV Platform"
                className="w-[90%] max-w-5xl rounded-2xl shadow-2xl"
                />
                </div>

                <div className="modules-list">
                    <div className="module-item">
                        <h3>⏱️ Next Hour Demand Prediction</h3>
                        <p>
                            Predicts EV charging demand for the next hour using
                            historical usage patterns and AI models.
                        </p>
                    </div>

                    <div className="module-item">
                        <h3>📈 Load Monitoring</h3>
                        <p>
                            Continuously monitors energy consumption to detect
                            peak loads and prevent grid overload.
                        </p>
                    </div>

                    <div className="module-item">
                        <h3>🚦 Free vs Busy Prediction</h3>
                        <p>
                            Predicts station availability to reduce waiting time
                            and improve charging experience.
                        </p>
                    </div>

                    <div className="module-item">
                        <h3>📍 New Station Recommendation</h3>
                        <p>
                            Recommends optimal locations for new EV charging stations
                            based on demand and usage data.
                        </p>
                    </div>
                </div>
            </div>
        </div>

      {/* Footer */}
      <div class="footer">
            <div class="footer-grid">
                <div>
                    <h3>⚡ EV Charge Intelligence</h3>
                    <p>
                        AI-powered platform for smart EV charging,
                        demand forecasting, and infrastructure planning.
                    </p>
                </div>

                <div>
                    <h3>Quick Links</h3>
                    <a href="#">Home</a>
                    <a href="#">Platform</a>
                    <a href="#">Products</a>
                    <a href="#">Contact</a>
                </div>

                <div>
                    <h3>Platform</h3>
                    <a href="#">Demand Forecasting</a>
                    <a href="#">Load Monitoring</a>
                    <a href="#">Free vs Busy</a>
                    <a href="#">New Station Planning</a>
                </div>

                <div>
                    <h3>Project Info</h3>
                    <p>
                        Academic Project • 2026
                        Built using Streamlit & AI
                    </p>
                </div>
            </div>

            <div class="footer-bottom">
                © 2026 EV Charge Intelligence. All rights reserved.
            </div>
        </div>
    </div>
  );
}
