import { useNavigate } from "react-router-dom";
import "./Landing.css";

function Landing() {
  const navigate = useNavigate();
  const lang = localStorage.getItem("lang") || "en";

  const translations = {
    en: {
      title: "Welcome to Waste to Value 🌱",
      subtitle: "Choose your mode to get started",
      farmerTitle: "Farmer Mode",
      farmerDesc: "Manage farming waste and resources",
      householdTitle: "Household Mode",
      householdDesc: "Handle household waste efficiently",
      logout: "Logout"
    },
    te: {
      title: "వేస్ట్ టు వ్యాల్యూ కు స్వాగతం 🌱",
      subtitle: "ప్రారంభించడానికి మీ మోడ్ ఎంచుకోండి",
      farmerTitle: "రైతు మోడ్",
      farmerDesc: "వ్యవసాయ వ్యర్థం మరియు వనరులను నిర్వహించండి",
      householdTitle: "గృహ మోడ్",
      householdDesc: "గృహ వ్యర్థాన్ని సమర్థవంతంగా నిర్వహించండి",
      logout: "లాగ్ అవుట్"
    },
    hi: {
      title: "वेस्ट टू वैल्यू में आपका स्वागत है 🌱",
      subtitle: "शुरू करने के लिए अपना मोड चुनें",
      farmerTitle: "किसान मोड",
      farmerDesc: "कृषि अपशिष्ट और संसाधनों का प्रबंधन करें",
      householdTitle: "घरेलू मोड",
      householdDesc: "घरेलू अपशिष्ट को कुशलतापूर्वक संभालें",
      logout: "लॉग आउट"
    }
  };

  const t = translations[lang];

  const logout = () => {
    localStorage.removeItem("loggedIn");
    navigate("/login");
  };

  return (
    <div className="landing-container">
      <h1 className="landing-title">{t.title}</h1>
      <p className="landing-subtitle">{t.subtitle}</p>

      <div className="mode-cards">
        <div className="mode-card" onClick={() => navigate("/farmer")}>
          🌾
          <h3>{t.farmerTitle}</h3>
          <p>{t.farmerDesc}</p>
        </div>

        <div className="mode-card" onClick={() => navigate("/household")}>
          🏠
          <h3>{t.householdTitle}</h3>
          <p>{t.householdDesc}</p>
        </div>
      </div>

      <br /><br />

      <button onClick={logout} style={{ background: "#2e7d32", color: "white", padding: "10px 20px", border: "none", borderRadius: "8px", cursor: "pointer" }}>{t.logout}</button>
    </div>
  );
}

export default Landing;
