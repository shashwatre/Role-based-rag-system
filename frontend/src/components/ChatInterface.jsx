import React, { useState, useRef, useEffect } from 'react';
import { sendChatMessage } from '../services/api';

const ChatInterface = ({ selectedRole }) => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim() || !selectedRole) return;

    const userQuery = input;
    setInput('');
    setMessages(prev => [...prev, { type: 'user', text: userQuery }]);
    setLoading(true);

    try {
      const response = await sendChatMessage(userQuery, selectedRole);
      setMessages(prev => [...prev, { 
        type: 'assistant', 
        text: response.answer, 
        sources: response.sources 
      }]);
    } catch (err) {
      setMessages(prev => [...prev, { 
        type: 'error', 
        text: 'Failed to get response. Ensure backend and Ollama are running.' 
      }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-[600px] bg-slate-800/50 rounded-2xl border border-slate-700 overflow-hidden shadow-2xl">
      {/* Header */}
      <div className="p-4 border-b border-slate-700 bg-slate-800/80 flex items-center justify-between">
        <h3 className="font-semibold text-white">AI Knowledge Assistant</h3>
        <div className="flex items-center gap-2">
          <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
          <span className="text-[10px] text-slate-400 uppercase tracking-widest font-bold">RAG Mode Active</span>
        </div>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4 scrollbar-thin scrollbar-thumb-slate-700 scrollbar-track-transparent">
        {messages.length === 0 && (
          <div className="h-full flex flex-col items-center justify-center text-slate-500 space-y-2">
            <div className="p-4 bg-slate-700/30 rounded-full">
              <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
              </svg>
            </div>
            <p className="text-sm font-medium">Ask anything about company documentation.</p>
          </div>
        )}
        
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[85%] rounded-2xl p-4 shadow-sm ${
              msg.type === 'user' 
                ? 'bg-blue-600 text-white rounded-tr-none' 
                : msg.type === 'error'
                ? 'bg-red-500/10 border border-red-500/20 text-red-400'
                : 'bg-slate-700 text-slate-100 rounded-tl-none border border-slate-600'
            }`}>
              <p className="text-sm leading-relaxed whitespace-pre-wrap">{msg.text}</p>
              
              {msg.sources && msg.sources.length > 0 && (
                <div className="mt-4 pt-3 border-t border-slate-600">
                  <p className="text-[10px] font-bold text-slate-400 uppercase mb-2 tracking-wider">Sources:</p>
                  <div className="flex flex-wrap gap-2">
                    {msg.sources.map((s, sIdx) => (
                      <div key={sIdx} className="group relative">
                        <span className="px-2 py-1 bg-slate-800 text-[10px] rounded border border-slate-600 text-slate-400 cursor-help hover:text-blue-300 hover:border-blue-500/50 transition-all">
                          📄 {s.doc_title}
                        </span>
                        <div className="absolute bottom-full left-0 mb-2 w-64 p-3 bg-slate-900 text-[10px] text-slate-300 rounded-lg shadow-xl opacity-0 group-hover:opacity-100 pointer-events-none border border-slate-700 z-50 transition-all">
                          <p className="font-bold text-blue-400 mb-1">Snippet:</p>
                          {s.chunk_text}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        ))}
        
        {loading && (
          <div className="flex justify-start">
            <div className="bg-slate-700 rounded-2xl rounded-tl-none p-4 border border-slate-600 flex gap-1">
              <span className="w-1.5 h-1.5 bg-slate-400 rounded-full animate-bounce"></span>
              <span className="w-1.5 h-1.5 bg-slate-400 rounded-full animate-bounce [animation-delay:0.2s]"></span>
              <span className="w-1.5 h-1.5 bg-slate-400 rounded-full animate-bounce [animation-delay:0.4s]"></span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <form onSubmit={handleSend} className="p-4 bg-slate-800/80 border-t border-slate-700">
        <div className="relative flex gap-2">
          <input
            type="text"
            placeholder={selectedRole ? "Ask a question..." : "Select a role to start chatting"}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            disabled={!selectedRole || loading}
            className="flex-1 bg-slate-900 border border-slate-700 rounded-xl px-4 py-3 text-sm text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all disabled:opacity-50 disabled:cursor-not-allowed"
          />
          <button
            type="submit"
            disabled={!input.trim() || !selectedRole || loading}
            className="px-6 bg-blue-600 hover:bg-blue-500 disabled:bg-slate-700 text-white rounded-xl font-semibold transition-all shadow-lg shadow-blue-600/20"
          >
            Send
          </button>
        </div>
      </form>
    </div>
  );
};

export default ChatInterface;
