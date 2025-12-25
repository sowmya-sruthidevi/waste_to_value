import { useState, useEffect } from "react";
import "../App.css";

// 🌐 Get selected language from Login
const selectedLang = localStorage.getItem("lang") || "en";

// 🔊 Language mapping
const LANG_MAP = {
  en: "en-IN",
  te: "te-IN",
  hi: "hi-IN"
};

// 📝 Placeholders by language
const PLACEHOLDERS = {
  en: "Type your waste details...",
  te: "మీ వ్యర్థాల గురించి టైప్ చేయండి...",
  hi: "अपने कचरे के बारे में लिखें..."
};

// 🎤 Browser Speech Recognition
const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;

function BaseChatbot({ title, greeting, mode }) {
  const [message, setMessage] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [isListening, setIsListening] = useState(false);
  const [isTyping, setIsTyping] = useState(false); // ✨ typing animation

  const speechLang = LANG_MAP[selectedLang] || "en-IN";

  // 🔊 Greeting on load
  useEffect(() => {
    const utter = new SpeechSynthesisUtterance(greeting);
    utter.lang = speechLang;
    utter.rate = 0.9;

    setTimeout(() => {
      speechSynthesis.cancel();
      speechSynthesis.speak(utter);
    }, 800);
  }, [greeting, speechLang]);

  // 🔊 Speak response
  const speak = (res) => {
    if (!res) return;

    const text = `
      ${res.title}.
      ${res.steps.join(". ")}.
      Time ${res.time}.
      Effort ${res.effort}.
      Usage ${res.usage}.
      Tip ${res.tip}.
    `;

    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = speechLang;
    utter.rate = 0.85;

    speechSynthesis.cancel();
    speechSynthesis.speak(utter);
  };

  // 📤 Send message
  const sendMessage = async () => {
    if (!message.trim() || isListening) return;

    // ➕ Add user message
    setChatHistory((prev) => [
      ...prev,
      { role: "user", text: message }
    ]);

    setIsTyping(true); // ✨ show typing

    try {
      const res = await fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message,
          mode,
          lang: selectedLang
        })
      });

      const data = await res.json();

      setIsTyping(false); // ✨ hide typing

      // ➕ Add bot message
      setChatHistory((prev) => [
        ...prev,
        { role: "bot", data }
      ]);

      setMessage("");
      setTimeout(() => speak(data), 600);
    } catch (err) {
      setIsTyping(false);
      console.error("Backend error:", err);
    }
  };

  // 🎤 Voice input
  const startListening = () => {
    if (!SpeechRecognition) {
      alert("Speech recognition works best in Chrome");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = speechLang;
    recognition.interimResults = false;

    setIsListening(true);

    recognition.onresult = (e) => {
      setMessage(e.results[0][0].transcript);
      recognition.stop();
      setIsListening(false);
      setTimeout(sendMessage, 400);
    };

    recognition.onerror = () => {
      recognition.stop();
      setIsListening(false);
    };

    recognition.start();
  };

  // 🔄 Logout
  const handleLogout = () => {
    localStorage.clear();
    window.location.href = "/";
  };

  return (
    <div className="app">
      {/* 🔄 Logout button */}
      <button className="logout-btn" onClick={handleLogout}>
        🔄 Logout
      </button>

      <h1>{title}</h1>

      {/* 💬 CHAT HISTORY */}
      <div className="chat-history">
        {chatHistory.map((msg, index) => (
          <div key={index} className={`chat-bubble ${msg.role}`}>
            {msg.role === "user" ? (
              <p>{msg.text}</p>
            ) : (
              <div>
                <h4>{msg.data.title}</h4>
                <ul>
                  {msg.data.steps.map((s, i) => (
                    <li key={i}>{s}</li>
                  ))}
                </ul>

                <p><b>⏳ Time:</b> {msg.data.time}</p>
                <p><b>💪 Effort:</b> {msg.data.effort}</p>
                <p><b>🌱 Usage:</b> {msg.data.usage}</p>

                {msg.data.disease && (
                  <p className="disease">
                    🩺 <b>Controls / Prevents:</b> {msg.data.disease}
                  </p>
                )}
              </div>
            )}
          </div>
        ))}

        {/* ✨ Typing animation */}
        {isTyping && (
          <div className="chat-bubble bot typing">
            <span className="dot"></span>
            <span className="dot"></span>
            <span className="dot"></span>
          </div>
        )}
      </div>

      {/* 💬 INPUT */}
      <div className="chat-box">
        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder={
            isListening ? "🎤 Speak now..." : PLACEHOLDERS[selectedLang]
          }
          lang={selectedLang}
          rows={2}
          disabled={isListening}
        />

        <button
          onClick={startListening}
          disabled={isListening}
          title="Speak"
          className={isListening ? "mic-listening" : ""}
        >
          🎤
        </button>

        <button onClick={sendMessage} disabled={!message.trim()}>
          Send
        </button>
      </div>
    </div>
  );
}

export default BaseChatbot;
