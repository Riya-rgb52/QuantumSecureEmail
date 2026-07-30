import { useState } from "react";
import Compose from "./Compose";
import Inbox from "./Inbox";
import Sent from "./Sent";


function Dashboard() {
  const [page, setPage] = useState("home");

  const logout = () => {
    localStorage.clear();
    window.location.reload();
  };

  return (
    <div style={{ display: "flex", height: "100vh" }}>
      {/* Sidebar */}
      <div
        style={{
          width: "250px",
          background: "#1f2937",
          color: "white",
          padding: "20px",
        }}
      >
        <h2>📧 Quantum Mail</h2>

        <hr />

        <p
          style={{ cursor: "pointer", margin: "15px 0" }}
          onClick={() => setPage("home")}
        >
          🏠 Home
        </p>

        <p
          style={{ cursor: "pointer", margin: "15px 0" }}
          onClick={() => setPage("inbox")}
        >
          📥 Inbox
        </p>

        <p
          style={{ cursor: "pointer", margin: "15px 0" }}
          onClick={() => setPage("sent")}
        >
          📤 Sent
        </p>

        <p
          style={{ cursor: "pointer", margin: "15px 0" }}
          onClick={() => setPage("compose")}
        >
          ✍ Compose
        </p>

        <br />

        <button
          onClick={logout}
          style={{
            width: "100%",
            padding: "10px",
            border: "none",
            borderRadius: "5px",
            cursor: "pointer",
            background: "#2563eb",
            color: "white",
          }}
        >
          Logout
        </button>
      </div>

      {/* Main Content */}
      <div
        style={{
          flex: 1,
          padding: "40px",
          background: "#f4f6f9",
        }}
      >
        {page === "home" && (
          <>
            <h1>Welcome {localStorage.getItem("user")} 👋</h1>

            <p>Quantum Secure Email Dashboard</p>

            <hr />

            <h3>Select an option from the sidebar.</h3>
          </>
        )}

        {page === "compose" && <Compose />}

        {page === "inbox" && <Inbox />}

       {page === "sent" && <Sent />}
      </div>
    </div>
  );
}

export default Dashboard;