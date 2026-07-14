"use client";

import { useState } from "react";
import Editor from "@monaco-editor/react";
import { useEffect } from "react";

export default function EditorPage() {

  const [language, setLanguage] =
    useState("python");

  const [status, setStatus] =
    useState("");

  const [code, setCode] = useState(
`print("Hello Shriya")

for i in range(5):
    print(i)
`
  );

  const [output, setOutput] =
    useState("");

  useEffect(() => {

    let socket: WebSocket;

    function connect() {

      socket = new WebSocket(
        "ws://localhost:8000/ws"
      );

      socket.onmessage = (event) => {

        console.log(event.data);
        const data = JSON.parse(event.data);
        setStatus(data.status);

      };

      socket.onclose = () => {

        console.log("Disconnected");

        setTimeout(() => {

          console.log("Reconnecting...");

          connect();

        }, 3000);

      };

    }

  connect();

  return () => {

    socket?.close();

  };

}, []);

  async function runCode() {

    try {

      setStatus("Queued");

      await new Promise(resolve =>
        setTimeout(resolve, 1000)
      );

      setStatus("Running");

      const endpoint =
        language === "python"
          ? "http://localhost:8000/execute"
          : "http://localhost:8000/execute-js";

      const response = await fetch(
        endpoint,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            code,
            stdin: "",
          }),
        }
      );

      const data = await response.json();

      setStatus("Completed");

      setOutput(
        data.stdout ||
        data.stderr ||
        "No Output"
      );

    } catch (error) {

      setStatus("Failed");

      setOutput(
        "Failed to connect to backend"
      );
    }
  }

  return (

    <div className="max-w-7xl mx-auto">

      <h1 className="text-4xl font-bold mb-6">
        Code Editor
      </h1>

      <div className="mb-4">

        <label className="mr-3">
          Language:
        </label>

        <select
          value={language}
          onChange={(e) =>
            setLanguage(e.target.value)
          }
          className="
            bg-gray-800
            p-2
            rounded
          "
        >
          <option value="python">
            Python
          </option>

          <option value="javascript">
            JavaScript
          </option>

        </select>

      </div>

      <button
        onClick={runCode}
        className="
          bg-blue-600
          px-4
          py-2
          rounded
          mb-4
        "
      >
        Run Code
      </button>

      <div className="mb-4">

        <span className="font-bold">
          Status:
        </span>{" "}

        {status}

      </div>

      <div className="
        border
        border-gray-700
        rounded-lg
        overflow-hidden
      ">

        <Editor
          height="500px"
          language={
            language === "python"
              ? "python"
              : "javascript"
          }
          theme="vs-dark"
          value={code}
          onChange={(value) =>
            setCode(value || "")
          }
        />

      </div>

      <div
        className="
        mt-6
        bg-gray-900
        p-4
        rounded-lg
      "
      >

      <h2 className="font-bold mb-2">
       Output
      </h2>

      <pre>{output}</pre>

      <div className="mt-4">

      <h2 className="font-bold">
        Execution Details
       </h2>

      <p>Language: {language}</p>

      <p>Status: {status}</p>

    </div>

  </div>

  </div>

  );
}