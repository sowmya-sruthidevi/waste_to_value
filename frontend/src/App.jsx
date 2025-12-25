import { Routes, Route, Navigate } from "react-router-dom";
import Login from "./pages/Login";
import Landing from "./pages/Landing";
import FarmerChatbot from "./pages/FarmerChatbot";
import HouseholdChatbot from "./pages/HouseholdChatbot";

function App() {
  const isLoggedIn = localStorage.getItem("loggedIn") === "true";

  return (
    <Routes>
      {/* LOGIN PAGE */}
      <Route path="/login" element={<Login />} />

      {/* PROTECTED HOME */}
      <Route
        path="/"
        element={isLoggedIn ? <Landing /> : <Navigate to="/login" />}
      />

      {/* FARMER CHATBOT */}
      <Route
        path="/farmer"
        element={isLoggedIn ? <FarmerChatbot /> : <Navigate to="/login" />}
      />

      {/* HOUSEHOLD CHATBOT */}
      <Route
        path="/household"
        element={isLoggedIn ? <HouseholdChatbot /> : <Navigate to="/login" />}
      />
    </Routes>
  );
}

export default App;
