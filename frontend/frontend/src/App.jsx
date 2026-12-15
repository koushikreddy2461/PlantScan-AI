
import { useState } from "react";
import {
  Leaf, Camera, Upload, ScanSearch, Sprout, ShieldCheck,
  Bug, FlaskConical, CloudSun, MapPin, TrendingUp,
  IndianRupee, Wheat, Trash2, LoaderCircle, AlertCircle,
  CheckCircle2, TreePine, Activity
} from "lucide-react";
import "./index.css";

const API = "https://plantscan-ai.onrender.com"
const districts = [
  "Alluri Sitharama Raju", "Anakapalli", "Ananthapuramu",
  "Annamayya", "Bapatla", "Chittoor",
  "Dr. B. R. Ambedkar Konaseema", "East Godavari", "Eluru",
  "Guntur", "Kakinada", "Krishna", "Kurnool", "Nandyal",
  "NTR", "Palnadu", "Parvathipuram Manyam", "Prakasam",
  "Sri Potti Sriramulu Nellore", "Sri Sathya Sai",
  "Srikakulam", "Tirupati", "Visakhapatnam",
  "Vizianagaram", "West Godavari", "YSR Kadapa"
];

function Section({ icon: Icon, title, children }) {
  return (
    <section className="result-card">
      <h2><Icon size={21} /> {title}</h2>
      {children}
    </section>
  );
}

function App() {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState("");
  const [district, setDistrict] = useState("Guntur");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);
  const [acres, setAcres] = useState(1);
  const [yieldPerAcre, setYieldPerAcre] = useState(2000);
  const [price, setPrice] = useState(25);
  const [costPerAcre, setCostPerAcre] = useState(15000);

  const handleImage = (file) => {
    if (!file) return;

    if (!["image/jpeg", "image/png"].includes(file.type)) {
      setError("Please upload a JPG or PNG image.");
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setError("Image must be smaller than 10 MB.");
      return;
    }

    setImage(file);
    setPreview(URL.createObjectURL(file));
    setResult(null);
    setError("");
  };

  const analyzePlant = async () => {
    if (!image) {
      setError("Please upload a plant image first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("image", image);
    formData.append("district", district);
    formData.append("organ", "auto");

    try {
      const response = await fetch(`${API}/api/identify`, {
        method: "POST",
        body: formData
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Plant identification failed.");
      }

      setResult(data);
    } catch (err) {
      setError(err.message || "Unable to connect to backend.");
    } finally {
      setLoading(false);
    }
  };

  const removeImage = () => {
    setImage(null);
    setPreview("");
    setResult(null);
    setError("");
  };

  const best = result?.best_match;
  const crop = result?.crop_advisory;
  const season = result?.season_advice;

  const production = Math.max(0, acres) * Math.max(0, yieldPerAcre);
  const turnover = production * Math.max(0, price);
  const expenses = Math.max(0, acres) * Math.max(0, costPerAcre);
  const profit = turnover - expenses;

  return (
    <div className="app">
      <header className="navbar">
        <a href="#" className="brand">
          <span className="brand-icon"><Leaf size={25} /></span>
          PlantScan <span>AI</span>
        </a>
        <span className="location-label"><MapPin size={16} /> Andhra Pradesh, India</span>
      </header>

      <main>
        <section className="hero">
          <div className="hero-tag"><Sprout size={15} /> SMART AGRICULTURE ASSISTANT</div>
          <h1>Know Your Plant.<br /><span>Grow Smarter.</span></h1>
          <p>
            Identify plants using AI and get crop information, pest protection,
            fertilizer recommendations and estimated farm revenue.
          </p>
        </section>

        <section className="scanner-card">
          <div className="scanner-heading">
            <div>
              <h2><ScanSearch size={23} /> Plant Scanner</h2>
              <p>Upload a clear photograph of your plant.</p>
            </div>
            <span className="secure-tag"><ShieldCheck size={15} /> AI Powered</span>
          </div>

          <div className="upload-area">
            {preview ? (
              <div className="preview-container">
                <img src={preview} alt="Uploaded plant" />
                <button className="remove-button" onClick={removeImage}>
                  <Trash2 size={17} /> Remove
                </button>
              </div>
            ) : (
              <label className="upload-label">
                <div className="upload-icon"><Camera size={34} /></div>
                <h3>Upload your plant photo</h3>
                <p>Choose a JPG or PNG image (maximum 10 MB)</p>
                <span className="choose-button"><Upload size={17} /> Choose Image</span>
                <input
                  type="file"
                  accept="image/jpeg,image/png"
                  onChange={(e) => handleImage(e.target.files?.[0])}
                  hidden
                />
              </label>
            )}
          </div>

          <div className="form-group">
            <label htmlFor="district">Select your farming district</label>
            <select
              id="district"
              value={district}
              onChange={(e) => setDistrict(e.target.value)}
            >
              {districts.map((d) => <option key={d}>{d}</option>)}
            </select>
          </div>

          <button
            className="analyze-button"
            onClick={analyzePlant}
            disabled={!image || loading}
          >
            {loading
              ? <><LoaderCircle className="spin" size={20} /> Analyzing plant...</>
              : <><ScanSearch size={20} /> Identify Plant & Analyze</>}
          </button>

          {error && <div className="error-message"><AlertCircle size={18} /> {error}</div>}
        </section>

        {result && (
          <section className="results">
            <div className="results-title">
              <span className="success-icon"><CheckCircle2 size={22} /></span>
              <div>
                <h2>Plant Analysis Results</h2>
                <p>Analysis completed successfully</p>
              </div>
            </div>

            {best ? (
              <div className="plant-identity">
                <span className="small-label">BEST MATCH</span>
                <h2>{best.common_names?.join(", ") || best.scientific_name}</h2>
                <p className="scientific-name">{best.scientific_name}</p>
                <div className="identity-details">
                  <div><span>Confidence</span><strong>{best.confidence}%</strong></div>
                  <div><span>Plant family</span><strong>{best.family}</strong></div>
                  <div><span>Crop category</span><strong>{crop?.crop_type || "Not classified"}</strong></div>
                </div>
              </div>
            ) : (
              <div className="error-message">No reliable plant match was found.</div>
            )}

            {crop ? (
              <>
                <Section icon={Sprout} title="Crop Growing Information">
                  <div className="info-grid">
                    <div className="info-item">
                      <span>Crop name</span><strong>{crop.crop_name}</strong>
                    </div>
                    <div className="info-item">
                      <span>Growing duration</span><strong>{crop.growing_days}</strong>
                    </div>
                    <div className="info-item">
                      <span>Crop type</span><strong>{crop.crop_type}</strong>
                    </div>
                  </div>
                </Section>

                <Section icon={Bug} title="Pest Identification & Protection">
                  {crop.pests?.map((pest, i) => (
                    <div className="pest-item" key={i}>
                      <h3><Bug size={17} /> {pest.name}</h3>
                      <p><b>Damage:</b> {pest.damage}</p>
                      <p><b>Prevention:</b> {pest.protection}</p>
                      <p><b>Protection recommendation:</b> {pest.pesticide}</p>
                    </div>
                  ))}
                  <p className="safety-note">
                    Always verify pest identity and check current local registrations,
                    label instructions, protective equipment and pre-harvest intervals
                    before using any pesticide.
                  </p>
                </Section>

                <Section icon={FlaskConical} title="Recommended Fertilizers">
                  <ul className="recommendation-list">
                    {crop.fertilizers?.map((item, i) => <li key={i}>{item}</li>)}
                  </ul>
                  <p className="muted">Final fertilizer quantities should be determined using a soil test and local agricultural advice.</p>
                </Section>

                <Section icon={TreePine} title="Suitable Soil">
                  <ul className="recommendation-list">
                    {crop.soil?.map((item, i) => <li key={i}>{item}</li>)}
                  </ul>
                </Section>

                <Section icon={CloudSun} title="Season Suitability">
                  <div className="season-box">
                    <span>Current assessment</span>
                    <strong>{season?.suitable || "Not available"}</strong>
                    <p>District: {district}</p>
                    <p>Current month: {season?.current_month}</p>
                    <p>Best season: {season?.best_season}</p>
                    <p>{season?.message}</p>
                    <p className="muted">{season?.warning}</p>
                  </div>
                </Section>
              </>
            ) : (
              <div className="error-message">
                This plant was identified, but detailed crop advice is not yet
                available in our initial crop database.
              </div>
            )}

            <Section icon={TrendingUp} title="Other Possible Plant Matches">
              {result.predictions?.slice(1).map((item, i) => (
                <div className="match-item" key={i}>
                  <div>
                    <strong>{item.common_names?.join(", ") || item.scientific_name}</strong>
                    <p>{item.scientific_name} · {item.family}</p>
                  </div>
                  <b>{item.confidence}%</b>
                </div>
              ))}
            </Section>
          </section>
        )}

        <section className="calculator-card">
          <div className="calculator-heading">
            <div className="calculator-icon"><IndianRupee size={25} /></div>
            <div>
              <h2>Crop Revenue Calculator</h2>
              <p>Estimate production, turnover and profit for your farm.</p>
            </div>
          </div>

          <div className="calculator-grid">
            <div className="form-group">
              <label>Land area (acres)</label>
              <input type="number" min="0" value={acres}
                onChange={(e) => setAcres(Number(e.target.value))} />
            </div>
            <div className="form-group">
              <label>Expected yield per acre (kg)</label>
              <input type="number" min="0" value={yieldPerAcre}
                onChange={(e) => setYieldPerAcre(Number(e.target.value))} />
            </div>
            <div className="form-group">
              <label>Expected selling price (₹/kg)</label>
              <input type="number" min="0" value={price}
                onChange={(e) => setPrice(Number(e.target.value))} />
            </div>
            <div className="form-group">
              <label>Growing cost per acre (₹)</label>
              <input type="number" min="0" value={costPerAcre}
                onChange={(e) => setCostPerAcre(Number(e.target.value))} />
            </div>
          </div>

          <div className="revenue-results">
            <div><span><Wheat size={16} /> Total production</span><strong>{production.toLocaleString("en-IN")} kg</strong></div>
            <div><span><IndianRupee size={16} /> Estimated turnover</span><strong>₹{turnover.toLocaleString("en-IN")}</strong></div>
            <div><span><Activity size={16} /> Estimated expenses</span><strong>₹{expenses.toLocaleString("en-IN")}</strong></div>
            <div className="profit-box">
              <span><TrendingUp size={16} /> Estimated profit</span>
              <strong>₹{profit.toLocaleString("en-IN")}</strong>
            </div>
          </div>
          <p className="muted">
            These are user-entered assumptions, not guaranteed yield or market forecasts.
            Actual results depend on crop variety, weather, soil, losses and market rates.
          </p>
        </section>

        <section className="features">
          <h2>Smart Farming with PlantScan AI</h2>
          <div className="feature-grid">
            <div><Camera /><h3>AI Identification</h3><p>Identify plants from photographs.</p></div>
            <div><Bug /><h3>Pest Protection</h3><p>Understand common crop pests.</p></div>
            <div><FlaskConical /><h3>Crop Nutrition</h3><p>Explore soil and fertilizer guidance.</p></div>
            <div><TrendingUp /><h3>Farm Economics</h3><p>Calculate your estimated revenue.</p></div>
          </div>
        </section>
      </main>

      <footer>
        <div className="brand"><Leaf size={21} /> PlantScan <span>AI</span></div>
        <p>Smart Agriculture. Better Decisions. Healthier Crops.</p>
        <p>© 2026 PlantScan AI</p>
      </footer>
    </div>
  );
}

export default App;
