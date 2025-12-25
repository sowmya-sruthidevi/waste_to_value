import { useState, useEffect } from "react";
import "../App.css";

// 🎤 Browser Speech Recognition
const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;

function HouseholdChatbot() {
  const [message, setMessage] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [isListening, setIsListening] = useState(false);

  const lang = localStorage.getItem("lang") || "en";
  const mode = "household"; // 🔒 LOCKED

  const translations = {
    en: {
      title: "🏠 Household Assistant",
      listeningPlaceholder: "🎤 Speak...",
      typingPlaceholder: "Type in English...",
      send: "Send",
      time: "Time",
      effort: "Effort",
      usage: "Usage",
      tip: "Tip",
      replay: "🔊 Replay"
    },
    te: {
      title: "🏠 గృహ సహాయకుడు",
      listeningPlaceholder: "🎤 మాట్లాడండి...",
      typingPlaceholder: "ఇంగ్లీష్ లేదా తెలుగు లో టైప్ చేయండి...",
      send: "పంపు",
      time: "సమయం",
      effort: "శ్రమ",
      usage: "ఉపయోగం",
      tip: "చిట్కా",
      replay: "🔊 మళ్లీ విను"
    },
    hi: {
      title: "🏠 घरेलू सहायक",
      listeningPlaceholder: "🎤 बोलें...",
      typingPlaceholder: "अंग्रेजी या हिंदी में टाइप करें...",
      send: "भेजें",
      time: "समय",
      effort: "प्रयास",
      usage: "उपयोग",
      tip: "टिप",
      replay: "🔊 फिर से सुनें"
    }
  };

  const t = translations[lang];

  // 🏠 FIRST GREETING AUTO SPEECH
  useEffect(() => {
    const greetingTexts = {
      en: "Hello. I will help you convert household and kitchen waste into useful value. You can speak or type.",
      te: "నమస్కారం. నేను మీ గృహ మరియు వంటగది వ్యర్థాలను ఉపయోగకరమైన విలువగా మార్చడంలో సహాయం చేస్తాను. మీరు మాట్లాడవచ్చు లేదా టైప్ చేయవచ్చు.",
      hi: "नमस्ते। मैं आपकी घरेलू और रसोई अपशिष्ट को उपयोगी मूल्य में बदलने में मदद करूंगा। आप बोल सकते हैं या टाइप कर सकते हैं।"
    };

    const greetingText = greetingTexts[lang];

    const utter = new SpeechSynthesisUtterance(greetingText);
    utter.lang = lang === "te" ? "te-IN" : lang === "hi" ? "hi-IN" : "en-US";
    utter.rate = 0.9;

    setTimeout(() => {
      speechSynthesis.cancel();
      speechSynthesis.speak(utter);
    }, 800);
  }, [lang]);

  // 🔊 Assistant speaks response
  const speak = (res) => {
    if (!res) return;

    let text = "";

    if (res.vegetables) {
      // Special handling for vegetables list
      text = `${res.name}. ${res.howToDo.join(". ")}. ఇక్కడ 30 రకాల వయార్ధాలు ఉన్నాయి: ${res.vegetables.slice(0, 10).map(v => v.name).join(", ")} మరియు మరిన్ని. ${res.dos ? "Do's: " + res.dos.join(", ") : ""}. ${res.donts ? "Don'ts: " + res.donts.join(", ") : ""}.`;
    } else {
      const textTemplates = {
        en: `
          ${res.name}.
          ${res.howToDo.join(". ")}.
          ${res.time ? "Time required " + res.time + "." : ""}
          Effort level ${res.effortLevel}.
          Usage ${res.whereToDo}.
          Tip ${res.diseaseImpact}.
          Eco benefit ${res.ecoBenefit}.
          ${res.dos ? "Do's: " + res.dos.join(", ") : ""}
          ${res.donts ? "Don'ts: " + res.donts.join(", ") : ""}
        `,
        te: `
          ${res.name}.
          ${res.howToDo.join(". ")}.
          ${res.time ? "అవసరమైన సమయం " + res.time + "." : ""}
          శ్రమ స్థాయి ${res.effortLevel}.
          ఉపయోగం ${res.whereToDo}.
          చిట్కా ${res.diseaseImpact}.
          పర్యావరణ ప్రయోజనం ${res.ecoBenefit}.
          ${res.dos ? "చేయవలసినవి: " + res.dos.join(", ") : ""}
          ${res.donts ? "చేయకూడనివి: " + res.donts.join(", ") : ""}
        `,
        hi: `
          ${res.name}.
          ${res.howToDo.join(". ")}.
          ${res.time ? "आवश्यक समय " + res.time + "." : ""}
          प्रयास स्तर ${res.effortLevel}.
          उपयोग ${res.whereToDo}.
          टिप ${res.diseaseImpact}.
          पर्यावरण लाभ ${res.ecoBenefit}.
          ${res.dos ? "करें: " + res.dos.join(", ") : ""}
          ${res.donts ? "न करें: " + res.donts.join(", ") : ""}
        `
      };

      text = textTemplates[lang];
    }

    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = lang === "te" ? "te-IN" : lang === "hi" ? "hi-IN" : "en-US";
    utter.rate = 0.85;

    speechSynthesis.cancel();
    speechSynthesis.speak(utter);
  };

  // 📤 Send message (TEXT)
  const sendMessage = async () => {
    if (!message.trim() || isListening) return;

    const userMessage = message;
    setMessage("");

    // Add user message to history
    setChatHistory(prev => [...prev, { type: 'user', text: userMessage }]);

    try {
      const res = await fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: userMessage,
          mode,
          lang
        })
      });

      if (!res.ok) {
        throw new Error("Backend error: " + res.status);
      }

      const data = await res.json();

      if (data.error) {
        setChatHistory(prev => [...prev, { type: 'bot', response: { name: "Error", howToDo: [data.response], time: "", effortLevel: "", whereToDo: "", diseaseImpact: "", ecoBenefit: "", dos: [], donts: [] } }]);
      } else {
        // Take the first result
        const result = data.results[0];
        setChatHistory(prev => [...prev, { type: 'bot', response: result }]);
        setTimeout(() => speak(result), 600);
      }
    } catch (err) {
      console.error("Backend error:", err);
      setChatHistory(prev => [...prev, { type: 'bot', response: { name: "Error", howToDo: ["Failed to get response. Check backend."], time: "", effortLevel: "", whereToDo: "", diseaseImpact: "", ecoBenefit: "", dos: [], donts: [] } }]);
    }
  };

  // 🎤 Voice input
  const startListening = () => {
    if (!SpeechRecognition) {
      alert("Speech recognition not supported. Use Chrome browser.");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = lang === "te" ? "te-IN" : lang === "hi" ? "hi-IN" : "en-US";
    recognition.interimResults = false;

    setIsListening(true);

    recognition.onresult = (event) => {
      const spokenText = event.results[0][0].transcript;
      setMessage(spokenText);

      recognition.stop();
      setIsListening(false);

      // auto send after voice
      setTimeout(() => sendMessage(), 400);
    };

    recognition.onerror = (e) => {
      console.error("Speech recognition error:", e);
      recognition.stop();
      setIsListening(false);
      if (e.error === "not-allowed") {
        alert("Microphone access denied. Please click the lock icon (🔒) in the address bar and allow microphone access, then refresh the page.");
      } else {
        alert("Mic error: " + e.error + ". Check browser permissions.");
      }
    };

    recognition.start();
  };

  return (
    <div className="chat-page">
      <div className="app">
      <h1>{t.title}</h1>

      {/* 💬 INPUT + MIC + SEND */}
      <div className="chat-box">
        {/* 🔑 TEXTAREA FOR EN + TE */}
        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder={
            isListening
              ? t.listeningPlaceholder
              : t.typingPlaceholder
          }
          lang={lang}
          rows={2}
          disabled={isListening}
        />

        {/* 🎤 Mic */}
        <button
          onClick={startListening}
          title="Speak"
          className={isListening ? "mic-listening" : ""}
          disabled={isListening}
        >
          🎤
        </button>

        <button onClick={sendMessage} disabled={!message.trim()}>
          {t.send}
        </button>
      </div>
      <p style={{ fontSize: '12px', color: '#666' }}>Note: Allow microphone in browser settings for voice input.</p>

      {/* 📦 CHAT HISTORY */}
      <div className="chat-history">
        {chatHistory.map((item, index) => (
          <div key={index} className={`chat-bubble ${item.type}`}>
            {item.type === 'user' ? (
              item.text
            ) : (
              <div>
                <h3>{item.response.name}</h3>
                <div>
                  <h4>🪜 How to Do</h4>
                  <ul>
                    {item.response.howToDo.map((s, i) => <li key={i}>{s}</li>)}
                  </ul>
                  {item.response.time && <p><b>⏳ {t.time}:</b> {item.response.time}</p>}
                  <p><b>💪 {t.effort}:</b> {item.response.effortLevel}</p>
                  <p><b>🌱 {t.usage}:</b> {item.response.whereToDo}</p>
                  <p><b>💡 {t.tip}:</b> {item.response.diseaseImpact}</p>
                  {item.response.dos && item.response.dos.length > 0 && (
                    <div>
                      <h4>Do's:</h4>
                      <ul>{item.response.dos.map((d, i) => <li key={i}>{d}</li>)}</ul>
                    </div>
                  )}
                  {item.response.donts && item.response.donts.length > 0 && (
                    <div>
                      <h4>Don'ts:</h4>
                      <ul>{item.response.donts.map((d, i) => <li key={i}>{d}</li>)}</ul>
                    </div>
                  )}
                  <p><b>🌍 Eco Benefit:</b> {item.response.ecoBenefit}</p>
                </div>
                <button onClick={() => speak(item.response)}>{t.replay}</button>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
    </div>
  );
}

export default HouseholdChatbot;
