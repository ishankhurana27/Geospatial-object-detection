import { useState, useRef } from 'react'
import './index.css'

import React from 'react'
import Topbar from './Components/Topbar'
import ImageUploader from './Components/ImageUploader'
import ImageDisplay from './Components/ImageDisplay'


const App = () => {
  const [processedImage, setProcessedImage] = useState(null);
  const [annotationUrl, setAnnotationUrl] = useState(null);

  // Accept both image and annotation URLs
  const handleImageProcessed = (imageUrl, annotationUrl) => {
    setProcessedImage(imageUrl);
    setAnnotationUrl(annotationUrl);
  };

    return (
      <div className='app'>
        <Topbar />
        <main className='main-content'>
          <h1 className='main-title'>Object Detection</h1>
          <div className='side-by-side-container'>
            <div className='side-by-side-item'>
              <ImageUploader onImageProcessed={handleImageProcessed} />
            </div>
            <div className='side-by-side-item'>
              <ImageDisplay imageUrl={processedImage} annotationUrl={annotationUrl} />
            </div>
          </div>
        </main>
      </div>
    )
}

export default App
