import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import "./Chat.css";

const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;

function Chat() {
  const { mode } = useParams();
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);
  const [listening, setListening] = useState(false);

  // 🌐 Language selected in Login
  const lang = localStorage.getItem("lang") || "en";

  // 🔊 Auto greeting on page load
  useEffect(() => {
    let greetingText = "";

    if (lang === "te") {
      greetingText =
        "నమస్కారం రైతు గారు 🙏 నేను మీ వ్యవసాయ వ్యర్థాలను ఉపయోగకరమైన విలువగా మార్చడంలో సహాయం చేస్తాను. మీరు ఏ వ్యర్థం గురించి అయినా అడగవచ్చు.";
    } else if (lang === "hi") {
      greetingText =
        "नमस्कार किसान भाई 🙏 मैं आपके कृषि अपशिष्ट को उपयोगी बनाने में आपकी मदद करूंगा। आप कोई भी प्रश्न पूछ सकते हैं।";
    } else {
      greetingText =
        "Hello farmer 🙏 I will help you convert agricultural waste into useful value. You can ask your questions.";
    }

    setMessages([{ from: "bot", text: greetingText }]);

    const utter = new SpeechSynthesisUtterance(greetingText);
    utter.lang =
      lang === "te" ? "te-IN" : lang === "hi" ? "hi-IN" : "en-US";
    utter.rate = 0.9;

    setTimeout(() => {
      speechSynthesis.cancel();
      speechSynthesis.speak(utter);
    }, 500);
  }, [lang]);

  // 📤 Send message
  const sendMessage = async (text) => {
    if (!text) return;

    // User bubble
    setMessages((prev) => [...prev, { from: "user", text }]);

    const res = await fetch("http://localhost:5000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: text,
        mode,
        lang,
      }),
    });

    const data = await res.json();

    // 🌾 Farmer-friendly reply (TEXT)
    let reply = "";

    if (lang === "te") {
      reply = `
🌾 రైతు గారు, మీ దగ్గర ఉన్న *${data.title}* తో ఇది చేయవచ్చు.

👉 చేయాల్సిన విధానం:
${data.steps}

⏱ పడే సమయం: ${data.time}
💪 అవసరమైన శ్రమ: ${data.effort}

🩺 ఇది తగ్గించే సమస్యలు / వ్యాధులు:
${data.disease}

📍 ఉపయోగం:
${data.usage}

❓ ఇంకా ఏ వ్యర్థం లేదా సమస్య గురించి తెలుసుకోవాలా?
`;
    } else if (lang === "hi") {
      reply = `
🌾 किसान भाई, आपके पास मौजूद *${data.title}* के लिए यह तरीका उपयोगी है।

👉 करने की विधि:
${data.steps}

⏱ समय: ${data.time}
💪 मेहनत: ${data.effort}

🩺 यह जिन रोगों को कम करता है:
${data.disease}

📍 उपयोग:
${data.usage}

❓ क्या आप किसी और अपशिष्ट या समस्या के बारे में जानना चाहते हैं?
`;
    } else {
      reply = `
🌾 Farmer, since you have *${data.title}*, here is how I can help you.

👉 Steps to follow:
${data.steps}

⏱ Time required: ${data.time}
💪 Effort needed: ${data.effort}

🩺 Helps reduce these problems / diseases:
${data.disease}

📍 Usage:
${data.usage}

❓ Would you like to ask about another waste or problem?
`;
    }

    setMessages((prev) => [...prev, { from: "bot", text: reply }]);

    // 🔊 FULL VOICE EXPLANATION (THIS WAS MISSING BEFORE)
    let speechText = "";

    if (lang === "te") {
      speechText = `
రైతు గారు,
${data.title} తో ఇది చేయవచ్చు.

చేయాల్సిన విధానం:
${data.steps}

పడే సమయం: ${data.time}
అవసరమైన శ్రమ: ${data.effort}

ఇది తగ్గించే వ్యాధులు:
${data.disease}

వాడకం:
${data.usage}

ఇంకా ఏ వ్యర్థం లేదా సమస్య గురించి తెలుసుకోవాలా?
`;
    } else if (lang === "hi") {
      speechText = `
किसान भाई,
${data.title} के लिए यह तरीका उपयोगी है।

विधि:
${data.steps}

समय: ${data.time}
मेहनत: ${data.effort}

यह रोगों को कम करता है:
${data.disease}

उपयोग:
${data.usage}

क्या आप कुछ और जानना चाहते हैं?
`;
    } else {
      speechText = `
Farmer,
Since you have ${data.title}, here is how it helps.

Steps:
${data.steps}

Time required: ${data.time}
Effort needed: ${data.effort}

It helps reduce these diseases:
${data.disease}

Usage:
${data.usage}

Would you like to ask about another waste or problem?
`;
    }

    const utter = new SpeechSynthesisUtterance(speechText);
    utter.lang =
      lang === "te" ? "te-IN" : lang === "hi" ? "hi-IN" : "en-US";
    utter.rate = 0.85;

    speechSynthesis.cancel();
    speechSynthesis.speak(utter);
  };

  // ➤ Send button
  const handleSend = () => {
    sendMessage(input);
    setInput("");
  };

  // 🎤 Mic input
  const startListening = () => {
    if (!SpeechRecognition) {
      alert("Speech recognition not supported");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang =
      lang === "te" ? "te-IN" : lang === "hi" ? "hi-IN" : "en-IN";

    recognition.start();
    setListening(true);

    recognition.onresult = (e) => {
      const spokenText = e.results[0][0].transcript;
      sendMessage(spokenText);
      setListening(false);
    };

    recognition.onerror = () => setListening(false);
  };

  return (
    <div className="chat-page">
      <div className="chat-card">
        <div className="chat-header">
          {mode === "farmer" ? "🌾 Farmer Chatbot" : "🏠 Household Chatbot"}
        </div>

        <div className="chat-body">
          {messages.map((m, i) => (
            <div key={i} className={`bubble ${m.from}`}>
              {m.text}
            </div>
          ))}
        </div>

        <div className="chat-input">
          <button
            className={listening ? "mic listening" : "mic"}
            onClick={startListening}
          >
            🎤
          </button>

          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Enter waste name..."
          />

          <button className="send" onClick={handleSend}>
            ➤
          </button>
        </div>
      </div>
    </div>
  );
}

export default Chat;
