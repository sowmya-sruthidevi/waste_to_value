import { useState } from "react";
import { useNavigate } from "react-router-dom";
import "./Login.css";

function Login() {
  const navigate = useNavigate();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [lang, setLang] = useState("en");

  const translations = {
    en: {
      title: "♻️ Waste to <span>Value</span>",
      subtitle: "Login to continue",
      username: "Username",
      password: "Password",
      login: "Login"
    },
    te: {
      title: "♻️ వేస్ట్ టు <span>వ్యాల్యూ</span>",
      subtitle: "కొనసాగించడానికి లాగిన్ చేయండి",
      username: "వినియోగదారు పేరు",
      password: "పాస్‌వర్డ్",
      login: "లాగిన్"
    },
    hi: {
      title: "♻️ वेस्ट टू <span>वैल्यू</span>",
      subtitle: "जारी रखने के लिए लॉगिन करें",
      username: "उपयोगकर्ता नाम",
      password: "पासवर्ड",
      login: "लॉगिन"
    }
  };

  const t = translations[lang];

  const handleSubmit = (e) => {
    e.preventDefault();

    if (username && password) {
      localStorage.setItem("loggedIn", "true");
      localStorage.setItem("username", username);
      localStorage.setItem("lang", lang);
      navigate("/");
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1 dangerouslySetInnerHTML={{ __html: t.title }}></h1>
        <p>{t.subtitle}</p>

        <form onSubmit={handleSubmit}>
          {/* Username */}
          <input
            type="text"
            placeholder={t.username}
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
          />

          {/* Password with eye icon */}
          <div className="password-wrapper">
            <input
              type={showPassword ? "text" : "password"}
              className="password-input"
              placeholder={t.password}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />

            <span
              className="eye-icon"
              onClick={() => setShowPassword(!showPassword)}
            >
              {showPassword ? "🙈" : "👁️"}
            </span>
          </div>

          {/* Language selector */}
          <select value={lang} onChange={(e) => setLang(e.target.value)}>
            <option value="en">English</option>
            <option value="te">తెలుగు (Telugu)</option>
            <option value="hi">हिंदी (Hindi)</option>
          </select>

          <button type="submit">{t.login}</button>
        </form>
      </div>
    </div>
  );
}

export default Login;
