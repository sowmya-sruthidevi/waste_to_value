import { useNavigate } from "react-router-dom";

function SelectMode() {
  const navigate = useNavigate();

  return (
    <div style={{
      height: "100vh",
      display: "flex",
      flexDirection: "column",
      justifyContent: "center",
      alignItems: "center",
      gap: "20px"
    }}>
      <h2>Select Mode</h2>

      <button onClick={() => navigate("/chat/farmer")}>
        🌾 Farmer Mode
      </button>

      <button onClick={() => navigate("/chat/household")}>
        🏠 Household Mode
      </button>
    </div>
  );
}

export default SelectMode;
