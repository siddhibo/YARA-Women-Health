import React from "react";
import "./Homepage.css";

const Homepage = () => {
  return (
    <div className="homepage-container">
      <header className="homepage-header">
        <h1 className="homepage-title">Welcome to YARA</h1>
        <p className="homepage-tagline">
          Empowering Women's Wellness with AI — Track, Predict & Thrive.
        </p>
        <button className="primary-button">Get Started</button>
      </header>

      <section className="features-section">
        <h2 className="section-heading">What YARA Offers</h2>
        <div className="features-grid">
          {/* PCOS Prediction — now clickable */}
          <a
            href="http://localhost:8080/"
            className="feature-card feature-link"
            style={{ textDecoration: "none", color: "inherit" }}
          >
            <h3>🩺 PCOS Prediction</h3>
            <p>AI-powered tool to detect early signs of PCOS.</p>
          </a>

          {/* Other features — remain static for now */}
          <div className="feature-card">
            <h3>📅 Period Tracker</h3>
            <p>Intuitive calendar with symptom logging.</p>
          </div>
          <div className="feature-card">
            <h3>🥗 Wellness Recommender</h3>
            <p>Personalized suggestions for diet & routine.</p>
          </div>
          <div className="feature-card">
            <h3>🔐 Health Education</h3>
            <p>Guides on sexual health & contraceptives.</p>
          </div>
          <div className="feature-card">
            <h3>✍️ Health Blogs</h3>
            <p>Curated & community-written articles.</p>
          </div>
          <div className="feature-card">
            <h3>💬 Safe Community</h3>
            <p>A space to ask, share & support anonymously.</p>
          </div>
        </div>
      </section>

      <section className="how-section">
        <h2 className="section-heading">How YARA Supports You</h2>
        <ol className="timeline">
          <li><strong>Sign up</strong> — Personalize your journey.</li>
          <li><strong>Enter health info</strong> — Confidential & secure.</li>
          <li><strong>AI Prediction</strong> — Instant PCOS insight.</li>
          <li><strong>Wellness Tips</strong> — Tailored just for you.</li>
          <li><strong>Community</strong> — You're not alone.</li>
        </ol>
      </section>

      <section className="cta-section">
        <h2>Ready to begin your wellness journey?</h2>
        <button className="primary-button">Start with the PCOS Predictor</button>
      </section>
    </div>
  );
};

export default Homepage;
