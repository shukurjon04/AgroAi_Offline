import React, { useState } from 'react';
import { Leaf, Mail, Lock, LogIn, UserPlus, Loader2 } from 'lucide-react';
import { authAPI } from '../services/api';

function Login({ setToken }) {
  const [isLogin, setIsLogin] = useState(true);
  const [loading, setLoading] = useState(false);
  const [formData, setFormData] = useState({
    email: '',
    password: '',
    username: ''
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      if (isLogin) {
        // Login uchun username ishlatish
        if (!formData.username || !formData.password) {
          alert('Username va parolni kiriting');
          setLoading(false);
          return;
        }
        const response = await authAPI.login(formData.username, formData.password);
        localStorage.setItem('token', response.data.access_token);
        localStorage.setItem('username', formData.username);
        setToken(response.data.access_token);
      } else {
        // Ro'yxatdan o'tish
        if (!formData.username || !formData.email || !formData.password) {
          alert('Barcha maydonlarni to\'ldiring');
          setLoading(false);
          return;
        }
        await authAPI.register(formData.username, formData.email, formData.password);
        alert('Roʻyxatdan oʻtish muvaffaqiyatli! Endi tizimga kiring.');
        setIsLogin(true);
        // Parolni tozalash, username va emailni saqlash
        setFormData({ ...formData, password: '' });
      }
    } catch (error) {
      console.error('Auth error:', error);
      const errorMsg = error.response?.data?.detail || 'Xatolik yuz berdi. Qaytadan urinib ko\'ring.';
      alert(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-emerald-50 via-white to-blue-50 p-4">
      <div className="w-full max-w-md">
        {/* Logo Section */}
        <div className="text-center mb-8 animate-fade-in">
          <div className="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-emerald-500 to-emerald-600 rounded-3xl shadow-xl mb-4">
            <Leaf size={40} className="text-white" />
          </div>
          <h1 className="text-4xl font-bold text-slate-800 mb-2">AgroAI Pro</h1>
          <p className="text-slate-500 font-medium">Aqlli qishloq xoʻjaligi platformasi</p>
        </div>

        {/* Login/Register Card */}
        <div className="bg-white rounded-3xl shadow-2xl border border-slate-100 overflow-hidden animate-slide-up">
          {/* Tabs */}
          <div className="flex border-b border-slate-100">
            <button
              onClick={() => setIsLogin(true)}
              className={`flex-1 py-4 font-bold text-sm uppercase tracking-wide transition ${
                isLogin
                  ? 'bg-emerald-50 text-emerald-600 border-b-2 border-emerald-600'
                  : 'text-slate-400 hover:text-slate-600'
              }`}
            >
              <LogIn size={16} className="inline mr-2" />
              Kirish
            </button>
            <button
              onClick={() => setIsLogin(false)}
              className={`flex-1 py-4 font-bold text-sm uppercase tracking-wide transition ${
                !isLogin
                  ? 'bg-blue-50 text-blue-600 border-b-2 border-blue-600'
                  : 'text-slate-400 hover:text-slate-600'
              }`}
            >
              <UserPlus size={16} className="inline mr-2" />
              Roʻyxatdan oʻtish
            </button>
          </div>

          {/* Form */}
          <form onSubmit={handleSubmit} className="p-8 space-y-6">
            {/* Username field - har doim ko'rsatish */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-slate-400 uppercase tracking-wide">
                Foydalanuvchi nomi
              </label>
              <div className="relative">
                <input
                  type="text"
                  value={formData.username}
                  onChange={(e) => setFormData({ ...formData, username: e.target.value })}
                  className="w-full px-4 py-3 pl-12 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
                  placeholder="username"
                  required
                />
                <UserPlus size={18} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
              </div>
            </div>

            {/* Email field - faqat ro'yxatdan o'tishda */}
            {!isLogin && (
              <div className="space-y-2 animate-fade-in">
                <label className="text-xs font-bold text-slate-400 uppercase tracking-wide">
                  Email
                </label>
                <div className="relative">
                  <input
                    type="email"
                    value={formData.email}
                    onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                    className="w-full px-4 py-3 pl-12 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white transition"
                    placeholder="email@example.com"
                    required
                  />
                  <Mail size={18} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
                </div>
              </div>
            )}

            <div className="space-y-2">
              <label className="text-xs font-bold text-slate-400 uppercase tracking-wide">
                Parol
              </label>
              <div className="relative">
                <input
                  type="password"
                  value={formData.password}
                  onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                  className="w-full px-4 py-3 pl-12 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
                  placeholder="••••••••"
                  required
                />
                <Lock size={18} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
              </div>
            </div>

            <button
              type="submit"
              disabled={loading}
              className={`w-full py-4 rounded-xl font-bold text-white shadow-lg transition flex items-center justify-center gap-2 ${
                isLogin
                  ? 'bg-gradient-to-r from-emerald-500 to-emerald-600 hover:from-emerald-600 hover:to-emerald-700'
                  : 'bg-gradient-to-r from-blue-500 to-blue-600 hover:from-blue-600 hover:to-blue-700'
              } disabled:opacity-50 disabled:cursor-not-allowed active:scale-95`}
            >
              {loading ? (
                <>
                  <Loader2 size={20} className="animate-spin" />
                  <span>Kuting...</span>
                </>
              ) : (
                <>
                  {isLogin ? <LogIn size={20} /> : <UserPlus size={20} />}
                  <span>{isLogin ? 'Kirish' : 'Roʻyxatdan oʻtish'}</span>
                </>
              )}
            </button>
          </form>

          {/* Footer */}
          <div className="px-8 pb-8 text-center">
            <p className="text-xs text-slate-400">
              {isLogin ? 'Hisobingiz yoʻqmi?' : 'Allaqachon hisobingiz bormi?'}
              <button
                onClick={() => setIsLogin(!isLogin)}
                className="ml-2 text-emerald-600 font-bold hover:underline"
              >
                {isLogin ? 'Roʻyxatdan oʻting' : 'Kirish'}
              </button>
            </p>
          </div>
        </div>

        {/* Features */}
        <div className="mt-8 grid grid-cols-3 gap-4 text-center animate-fade-in">
          <div className="bg-white/50 backdrop-blur-sm p-4 rounded-2xl border border-white/50">
            <div className="text-2xl mb-2">🌾</div>
            <p className="text-xs font-bold text-slate-600">Ekin Tavsiyasi</p>
          </div>
          <div className="bg-white/50 backdrop-blur-sm p-4 rounded-2xl border border-white/50">
            <div className="text-2xl mb-2">🔬</div>
            <p className="text-xs font-bold text-slate-600">AI Tahlil</p>
          </div>
          <div className="bg-white/50 backdrop-blur-sm p-4 rounded-2xl border border-white/50">
            <div className="text-2xl mb-2">📈</div>
            <p className="text-xs font-bold text-slate-600">Hosil Prognozi</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Login;
