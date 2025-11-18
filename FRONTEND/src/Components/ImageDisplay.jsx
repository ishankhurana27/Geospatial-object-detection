

import React, { useState, useEffect } from 'react';
import '../Css/ImageDisplay.css';

const ImageDisplay = ({ imageUrl, annotationUrl }) => {
  const [annotation, setAnnotation] = useState('');

  useEffect(() => {
    if (annotationUrl) {
      fetch(annotationUrl)
        .then(res => res.text())
        .then(text => setAnnotation(text))
        .catch(() => setAnnotation('Failed to load annotation'));
    } else {
      setAnnotation('');
    }
  }, [annotationUrl]);

  if (!imageUrl) {
    return null;
  }

  return (
    <div className="image-display-container">
      <h2 className="section-title">Processed Image</h2>
      <div className="image-wrapper" style={{ position: 'relative' }}>
        <img
          src={imageUrl}
          alt="Processed"
          className="processed-image"
        />
      </div>
      {annotation && (
        <div className="annotation-section">
          {(() => {
            const lines = annotation.split('\n')
              .map(line => line.trim())
              .filter(line => line.length > 0);
            
            // Only show the first detection (single port view)
            const line = lines[0];
            const match = line?.match(/^class: (.*?), conf: ([0-9.]+), box: \[(.*)\]$/);
            
            if (!match) {
              return <div style={{textAlign: 'center'}}>No detections</div>;
            }

            return (
              <div className="table-container">
                <table className="detection-table">
                  <thead>
                    <tr>
                      <th>Parameter</th>
                      <th>Value</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr>
                      <td>Class</td>
                      <td>{match[1]}</td>
                    </tr>
                    <tr>
                      <td>Confidence Score</td>
                      <td>{(parseFloat(match[2]) * 100).toFixed(2)}%</td>
                    </tr>
                  </tbody>
                </table>
              </div>
            );
          })()}
        </div>
      )}
    </div>
  );
};

export default ImageDisplay;