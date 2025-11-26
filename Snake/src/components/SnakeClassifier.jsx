import { useState, useRef } from 'react'

const SnakeClassifier = () => {
  const [image, setImage] = useState(null)
  const [preview, setPreview] = useState(null)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const fileInputRef = useRef(null)

  const handleImageUpload = (e) => {
    const file = e.target.files?.[0]
    if (file) {
      // Validate file type
      if (!file.type.startsWith('image/')) {
        setError('Please upload a valid image file')
        return
      }

      // Validate file size (max 10MB)
      if (file.size > 10 * 1024 * 1024) {
        setError('Image size must be less than 10MB')
        return
      }

      setImage(file)
      const reader = new FileReader()
      reader.onloadend = () => {
        setPreview(reader.result)
      }
      reader.readAsDataURL(file)
      setResult(null)
      setError(null)
    }
  }

  const handleDragOver = (e) => {
    e.preventDefault()
    e.stopPropagation()
  }

  const handleDrop = (e) => {
    e.preventDefault()
    e.stopPropagation()
    
    const file = e.dataTransfer.files?.[0]
    if (file) {
      const fakeEvent = { target: { files: [file] } }
      handleImageUpload(fakeEvent)
    }
  }

  const handleClassify = async () => {
    if (!image) {
      setError('Please upload an image first')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const reader = new FileReader()
      reader.onloadend = async () => {
        const base64Image = reader.result

        const response = await fetch('/api/classify', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ image: base64Image }),
        })

        const data = await response.json()

        if (!response.ok || !data.success) {
          throw new Error(data.error || 'Classification failed')
        }

        setResult(data.result)
        setLoading(false)
      }
      reader.readAsDataURL(image)
    } catch (err) {
      setError(err.message || 'An error occurred during classification')
      setLoading(false)
    }
  }

  const handleReset = () => {
    setImage(null)
    setPreview(null)
    setResult(null)
    setError(null)
    if (fileInputRef.current) {
      fileInputRef.current.value = ''
    }
  }

  return (
    <div className="min-h-screen bg-dark-bg text-dark-text py-8 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Main Card */}
        <div className="bg-dark-card rounded-2xl shadow-2xl p-6 md:p-8 border border-dark-border fade-in">
          {/* Upload Section */}
          <div className="mb-6">
            <label className="block text-sm font-medium mb-3 text-dark-text">
              Upload Snake Image
            </label>
            <div
              onDragOver={handleDragOver}
              onDrop={handleDrop}
              className="border-2 border-dashed border-dark-border rounded-lg p-8 md:p-12 text-center hover:border-venom-warning transition-colors cursor-pointer"
              onClick={() => !preview && fileInputRef.current?.click()}
            >
              {preview ? (
                <div className="space-y-4">
                  <img
                    src={preview}
                    alt="Preview"
                    className="max-w-full max-h-64 mx-auto rounded-lg shadow-lg"
                  />
                  <button
                    onClick={(e) => {
                      e.stopPropagation()
                      handleReset()
                    }}
                    className="text-venom-danger hover:text-venom-warning transition-colors text-sm"
                  >
                    Remove Image
                  </button>
                </div>
              ) : (
                <div className="flex flex-col items-center">
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={handleImageUpload}
                    className="hidden"
                    id="image-upload"
                  />
                  <svg
                    className="w-16 h-16 text-dark-textSecondary mb-4"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
                    />
                  </svg>
                  <span className="text-dark-textSecondary mb-2">
                    Click to upload or drag and drop
                  </span>
                  <span className="text-xs text-dark-textSecondary">
                    PNG, JPG, JPEG up to 10MB
                  </span>
                </div>
              )}
            </div>
          </div>

          {/* Classify Button */}
          {preview && !result && !loading && (
            <button
              onClick={handleClassify}
              className="w-full bg-gradient-to-r from-venom-danger to-venom-warning text-white font-bold py-3 px-6 rounded-lg hover:opacity-90 transition-opacity shadow-lg slide-up"
            >
              Classify Snake
            </button>
          )}

          {/* Error Message */}
          {error && (
            <div className="mt-4 bg-red-900/20 border border-red-500 rounded-lg p-4 text-red-400 slide-up">
              <div className="flex items-center">
                <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                </svg>
                {error}
              </div>
            </div>
          )}

          {/* Loading State */}
          {loading && (
            <div className="mt-6 text-center slide-up">
              <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-venom-warning"></div>
              <p className="mt-4 text-dark-textSecondary">
                Analyzing snake image with AI...
              </p>
            </div>
          )}

          {/* Results Section */}
          {result && (
            <div className="mt-6 space-y-4 slide-up">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-2xl font-bold">Classification Results</h2>
                <button
                  onClick={handleReset}
                  className="text-dark-textSecondary hover:text-dark-text transition-colors text-sm"
                >
                  Classify Another
                </button>
              </div>

              {/* Snake Name Card */}
              <div className="bg-dark-surface rounded-lg p-4 md:p-6 border border-dark-border">
                <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
                  <div>
                    <h3 className="text-2xl md:text-3xl font-bold mb-1">
                      {result.snake_name}
                    </h3>
                    <p className="text-dark-textSecondary italic text-sm md:text-base">
                      {result.scientific_name}
                    </p>
                  </div>
                  <div
                    className={`px-4 py-2 rounded-full font-bold text-sm md:text-base text-center ${
                      result.venomous
                        ? 'bg-venom-danger text-white'
                        : 'bg-venom-safe text-white'
                    }`}
                  >
                    {result.venomous ? '⚠️ VENOMOUS' : '✓ NON-VENOMOUS'}
                  </div>
                </div>
              </div>

              {/* Venom Impact */}
              {result.venomous && (
                <div className="bg-dark-surface rounded-lg p-4 md:p-6 border border-dark-border">
                  <div className="flex items-center mb-3">
                    <span className="text-2xl mr-2">☠️</span>
                    <h4 className="text-lg font-semibold text-venom-danger">
                      Venom Impact on Humans
                    </h4>
                  </div>
                  <p className="text-dark-textSecondary leading-relaxed whitespace-pre-line">
                    {result.venom_impact}
                  </p>
                </div>
              )}

              {/* Precautions */}
              <div className="bg-dark-surface rounded-lg p-4 md:p-6 border border-dark-border">
                <div className="flex items-center mb-3">
                  <span className="text-2xl mr-2">🛡️</span>
                  <h4 className="text-lg font-semibold text-venom-warning">
                    Safety Precautions
                  </h4>
                </div>
                <p className="text-dark-textSecondary leading-relaxed whitespace-pre-line">
                  {result.precautions}
                </p>
              </div>

              {/* Additional Info */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="bg-dark-surface rounded-lg p-4 border border-dark-border">
                  <div className="flex items-center mb-2">
                    <span className="text-xl mr-2">🌍</span>
                    <h4 className="text-sm font-semibold text-dark-textSecondary">
                      Habitat
                    </h4>
                  </div>
                  <p className="text-dark-text text-sm">{result.habitat}</p>
                </div>
                <div className="bg-dark-surface rounded-lg p-4 border border-dark-border">
                  <div className="flex items-center mb-2">
                    <span className="text-xl mr-2">🗺️</span>
                    <h4 className="text-sm font-semibold text-dark-textSecondary">
                      Distribution
                    </h4>
                  </div>
                  <p className="text-dark-text text-sm">{result.distribution}</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default SnakeClassifier
