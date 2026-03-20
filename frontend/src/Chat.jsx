import React, { useState } from "react";

function Chat() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);

  const sendMessage = async () => {
    console.log("Button clicked");
    console.log("Message:", message);

    if (!message) {
      console.log("Message empty ❌");
      return;
    }

    try {
      console.log("Calling API...");

      const res = await fetch("http://127.0.0.1:8000/ai/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: message }),
      });

      console.log("API called ✅");

      const data = await res.json();
      console.log("Response:", data);

      setChat((prev) => [
        ...prev,
        { sender: "user", text: message },
        { sender: "bot", text: data.response },
      ]);

      setMessage("");
    } catch (error) {
      console.error("Error ❌:", error);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>CRM AI HCP Module</h2>

      {/* Chat display */}
      <div style={{ marginBottom: "20px" }}>
        {chat.map((msg, index) => (
          <div key={index}>
            <b>{msg.sender}:</b> {msg.text}
          </div>
        ))}
      </div>

      {/* Input */}
      <input
        type="text"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Type message..."
        style={{ padding: "10px", width: "70%" }}
      />

      {/* Button */}
      <button
        onClick={sendMessage}
        style={{ padding: "10px", marginLeft: "10px" }}
      >
        Send
      </button>
    </div>
  );
}

export default Chat;
      