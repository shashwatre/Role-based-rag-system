import React, { useState } from 'react';
import { uploadDocument } from '../services/api';

const UploadPanel = ({ selectedRole }) => {
  const [file, setFile] = useState(null);
  const [allowedRoles, setAllowedRoles] = useState('');
  const [uploading, setUploading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return;

    setUploading(true);
    setResult(null);
    setError(null);

    try {
      const data = await uploadDocument(file, allowedRoles);
      setResult(data);
      setFile(null);
      setAllowedRoles('');
      // Clear input manually if needed
      e.target.reset();
    } catch (err) {
      setError(err.response?.data?.detail || 'Upload failed. Check file type (PDF/TXT).');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="bg-slate-800/50 p-6 rounded-2xl border border-slate-700">
      <h3 className="text-lg font-semibold text-white mb-4">Knowledge Upload</h3>
      
      <form onSubmit={handleUpload} className="space-y-4">
        <div className="space-y-2">
          <label className="block text-xs font-medium text-slate-400 uppercase tracking-wider">
            Document File (PDF or TXT)
          </label>
          <input
            type="file"
            onChange={(e) => setFile(e.target.files[0])}
            className="block w-full text-sm text-slate-300
              file:mr-4 file:py-2 file:px-4
              file:rounded-full file:border-0
              file:text-sm file:font-semibold
              file:bg-blue-600/20 file:text-blue-400
              hover:file:bg-blue-600/30 transition-all cursor-pointer"
            accept=".pdf,.txt"
            required
          />
        </div>

        <div className="space-y-2">
          <label className="block text-xs font-medium text-slate-400 uppercase tracking-wider">
            Restrict to Roles (Optional)
          </label>
          <input
            type="text"
            placeholder="e.g. backend_dev,manager"
            value={allowedRoles}
            onChange={(e) => setAllowedRoles(e.target.value)}
            className="w-full bg-slate-900 border border-slate-700 rounded-lg p-2.5 text-sm text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all"
          />
          <p className="text-[10px] text-slate-500 italic">Comma-separated role IDs. Leave empty for public access.</p>
        </div>

        <button
          type="submit"
          disabled={uploading || !file}
          className={`w-full py-2.5 rounded-lg font-semibold transition-all ${
            uploading || !file
              ? 'bg-slate-700 text-slate-500 cursor-not-allowed'
              : 'bg-blue-600 hover:bg-blue-500 text-white shadow-lg shadow-blue-600/20'
          }`}
        >
          {uploading ? 'Processing...' : 'Upload & Index'}
        </button>
      </form>

      {result && (
        <div className="mt-4 p-3 bg-emerald-500/10 border border-emerald-500/20 rounded-lg">
          <p className="text-xs text-emerald-400 font-medium">✅ {result.message}</p>
          <p className="text-[10px] text-emerald-400/70 mt-1">
            Processed "{result.filename}" into {result.chunk_count} semantic chunks.
          </p>
        </div>
      )}

      {error && (
        <div className="mt-4 p-3 bg-red-500/10 border border-red-500/20 rounded-lg">
          <p className="text-xs text-red-400 font-medium">❌ {error}</p>
        </div>
      )}
    </div>
  );
};

export default UploadPanel;
