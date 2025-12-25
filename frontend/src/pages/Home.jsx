function Home() {
  const lang = localStorage.getItem("lang");

  const text = {
    en: "Welcome to Waste to Value",
    te: "వేస్ట్ టు వ్యాల్యూ కు స్వాగతం",
    hi: "वेस्ट टू वैल्यू में आपका स्वागत है",
  };

  return (
    <div style={{ padding: "40px" }}>
      <h1>✅ {text[lang] || text.en}</h1>
      <p>You have successfully logged in.</p>
    </div>
  );
}

export default Home;
