import React, { useState } from "react";
import axios from "axios";

function DetectShip() {
  const [imagePath, setImagePath] = useState("");
  const [resultUrl, setResultUrl] = useState("");

  const handleDetect = async () => {
    try {
      const res = await axios.post("http://localhost:5000/detect", {
        image_path: imagePath,
      });

      setResultUrl("http://localhost:5000" + res.data.annotated_path);
    } catch (err) {
      console.error(err);
      alert("Detection failed");
    }
  };

  return (
    <div>
      <input
        type="text"
        placeholder="Enter image path"
        value={imagePath}
        onChange={(e) => setImagePath(e.target.value)}
      />
      <button onClick={handleDetect}>Run Detection</button>

      {resultUrl && (
        <div>
          <h3>Annotated Result:</h3>
          <img src={resultUrl} alt="Annotated" width="400" />
        </div>
      )}
    </div>
  );
}

export default DetectShip;
