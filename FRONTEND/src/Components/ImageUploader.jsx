import React, { useState, useRef } from 'react';
import '../Css/Imageuploader.css';

const ImageUploader = ({ onImageProcessed }) => {
    const [isDragging, setIsDragging] = useState(false);
    const [uploadProgress, setUploadProgress] = useState(0);
    const [isUploading, setIsUploading] = useState(false);
    const [error, setError] = useState(null);
    const fileInputRef = useRef(null);

    // Handle drag events
    const handleDragEnter = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setIsDragging(true);
    };

    const handleDragLeave = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setIsDragging(false);
    };

    const handleDragOver = (e) => {
        e.preventDefault();
        e.stopPropagation();
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setIsDragging(false);

        const files = e.dataTransfer.files;
        if (files && files[0]) {
            handleFile(files[0]);
        }
    };

    // Handle file selection from input
    const handleFileSelect = (e) => {
        const files = e.target.files;
        if (files && files[0]) {
            handleFile(files[0]);
        }
    };


    // Process the selected file
    const handleFile = (file) => {
        setError(null);

        // Validate file type
        if (!file.type.startsWith('image/')) {
            setError('Please select an image file');
            return;
        }

        // Validate file size (10MB limit)
        const maxSize = 10 * 1024 * 1024; // 10MB in bytes
        if (file.size > maxSize) {
            setError('File size must be less than 10MB');
            return;
        }

        uploadToBackend(file);
    };

    // Upload image to Flask backend
    const uploadToBackend = async (file) => {
        setIsUploading(true);
        setUploadProgress(0);
        setError(null);

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch('http://localhost:5000/detect', {
                method: 'POST',
                body: formData,
            });

            if (!response.ok) {
                const err = await response.json();
                setError(err.error || 'Upload failed');
                setIsUploading(false);
                return;
            }

            const data = await response.json();
            // Add cache-busting query param to force reload
            const annotatedUrl = `http://localhost:5000${data.annotated_path}?t=${Date.now()}`;
            const annotationUrl = data.annotation_path ? `http://localhost:5000${data.annotation_path}?t=${Date.now()}` : null;
            onImageProcessed(annotatedUrl, annotationUrl);
            setIsUploading(false);
            setUploadProgress(100);
        } catch (err) {
            setError('Failed to upload or process image');
            setIsUploading(false);
        }
    };

    // Trigger file input click
    const handleButtonClick = () => {
        fileInputRef.current.click();
    };

    return (
        <div className="upload-container">
            <h2 className="section-title">Upload Image</h2>
            <div
                className={`upload-area ${isDragging ? 'dragging' : ''} ${error ? 'error' : ''}`}
                onDragEnter={handleDragEnter}
                onDragLeave={handleDragLeave}
                onDragOver={handleDragOver}
                onDrop={handleDrop}
            >
                <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={handleFileSelect}
                    className="file-input"
                />

                <div className="upload-content">
                    <svg className="upload-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
                        <polyline points="17 8 12 3 7 8" />
                        <line x1="12" y1="3" x2="12" y2="15" />
                    </svg>

                    <p className="upload-text">
                        Drag and drop an image here, or click to select
                    </p>

                    <button
                        className="upload-button"
                        onClick={handleButtonClick}
                        disabled={isUploading}
                    >
                        {isUploading ? 'Uploading...' : 'Choose Image'}
                    </button>

                    {error && (
                        <p className="error-message">{error}</p>
                    )}
                </div>
            </div>

            {isUploading && (
                <div className="progress-container">
                    <div className="progress-bar">
                        <div
                            className="progress-fill"
                            style={{ width: `${uploadProgress}%` }}
                        />
                    </div>
                    <p className="progress-text">{uploadProgress}% uploaded</p>
                </div>
            )}
        </div>
    );
};

export default ImageUploader;