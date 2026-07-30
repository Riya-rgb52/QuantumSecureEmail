import { useEffect, useState } from "react";
import API from "../services/api";

function Sent() {
  const [emails, setEmails] = useState([]);

  useEffect(() => {
    fetchSent();
  }, []);

  const fetchSent = async () => {
    try {
      const email = localStorage.getItem("email");

      const res = await API.get(`/sent/${email}`);

      setEmails(res.data);
    } catch (err) {
      console.log(err);
    }
  };

  const deleteEmail = async (id) => {
    try {
      const res = await API.delete(`/delete/${id}`);

      alert(res.data.status);

      fetchSent();
    } catch (err) {
      console.log(err);
      alert("Failed to delete email");
    }
  };

  return (
    <div>
      <h2>📤 Sent Emails</h2>

      {emails.length === 0 ? (
        <p>No Sent Emails</p>
      ) : (
        emails.map((mail) => (
          <div
            key={mail._id}
            style={{
              border: "1px solid #ddd",
              borderRadius: "10px",
              padding: "15px",
              marginBottom: "15px",
              background: "white",
              boxShadow: "0 2px 5px rgba(0,0,0,0.1)"
            }}
          >
            <h3>{mail.subject}</h3>

            <p>
              <b>To:</b> {mail.receiver}
            </p>

            <p>{mail.message}</p>

            <button
              onClick={() => deleteEmail(mail._id)}
              style={{
                background: "red",
                color: "white",
                border: "none",
                padding: "10px 15px",
                borderRadius: "5px",
                cursor: "pointer",
                marginTop: "10px"
              }}
            >
              🗑 Delete
            </button>
          </div>
        ))
      )}
    </div>
  );
}

export default Sent;