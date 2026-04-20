import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, useNavigate, useLocation } from 'react-router-dom';
import { LayoutDashboard, Scan, TrendingUp, Sprout, LogOut, Leaf, MapPin, Bell, User, ChevronDown, Settings, Menu, X } from 'lucide-react';
import Dashboard from './components/Dashboard';
import DiseaseDetection from './components/DiseaseDetection';
import YieldForecast from './components/YieldForecast';
import CropRecommendation from './components/CropRecommendation';
import ProfileSettings from './components/ProfileSettings';
import Login from './components/Login';

function AppContent({ setToken }) {
  const navigate = useNavigate();
  const location = useLocation();
  const [selectedRegion, setSelectedRegion] = useState('Fargʻona viloyati');
  const [showRegionDropdown, setShowRegionDropdown] = useState(false);
  const [showUserMenu, setShowUserMenu] = useState(false);
  const [username, setUsername] = useState('Fermer');
  const [isSidebarOpen, setSidebarOpen] = useState(false);

  const regions = [
    "Fargʻona viloyati",
    "Toshkent viloyati",
    "Samarqand viloyati",
    "Andijon viloyati",
    "Namangan viloyati",
    "Qashqadaryo viloyati",
    "Surxondaryo viloyati",
    "Buxoro viloyati",
    "Xorazm viloyati",
    "Jizzax viloyati",
    "Sirdaryo viloyati",
    "Navoiy viloyati",
    "Qoraqalpogʻiston"
  ];

  useEffect(() => {
    // Get username from localStorage or token
    const storedUsername = localStorage.getItem('username') || 'Fermer';
    setUsername(storedUsername);
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('username');
    setToken(null);
    navigate('/');
  };

  const navItems = [
    { path: '/', label: 'Asosiy Dashboard', icon: <LayoutDashboard size={20} /> },
    { path: '/disease', label: 'Kasallik Skaneri', icon: <Scan size={20} /> },
    { path: '/forecast', label: 'Agro-Ensiklopediya', icon: <TrendingUp size={20} /> },
    { path: '/recommendation', label: 'Aqlli Tavsiya (DSS)', icon: <Sprout size={20} /> }
  ];

  const NavItem = ({ path, icon, label }) => (
    <button
      onClick={() => { navigate(path); setSidebarOpen(false); }}
      className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 ${
        location.pathname === path
          ? 'bg-emerald-600 text-white shadow-lg shadow-emerald-200' 
          : 'text-slate-500 hover:bg-slate-100'
      }`}
    >
      <div className="shrink-0">{icon}</div>
      <span className="font-semibold text-sm whitespace-nowrap overflow-hidden text-ellipsis">{label}</span>
    </button>
  );

  return (
    <div className="h-screen flex bg-slate-50 overflow-hidden">
      {/* Sidebar */}
      <aside className={`fixed inset-y-0 left-0 z-50 w-64 bg-white border-r border-slate-100 transform transition-transform duration-300 ease-in-out lg:relative lg:translate-x-0 ${isSidebarOpen ? 'translate-x-0 shadow-2xl' : '-translate-x-full'}`}>
        <div className="flex flex-col h-full overflow-hidden">
          {/* Sidebar Header (Fixed) */}
          <div className="p-6 shrink-0">
            <div className="flex items-center gap-2 text-emerald-600">
              <Leaf size={32} className="shrink-0" />
              <h1 className="text-xl font-black tracking-tight">AgroAI Pro</h1>
            </div>
          </div>
          
          {/* Navigation (Scrollable Area) */}
          <nav className="flex-1 overflow-y-auto px-6 space-y-2 py-2 scrollbar-hide">
            {navItems.map((item) => (
              <NavItem key={item.path} path={item.path} icon={item.icon} label={item.label} />
            ))}
          </nav>

          {/* Sidebar Footer (Fixed at Bottom) */}
          <div className="p-6 border-t border-slate-100 space-y-2 shrink-0 bg-white">
             <button 
               onClick={() => { navigate('/profile'); setSidebarOpen(false); }}
               className="w-full flex items-center gap-3 px-4 py-3 rounded-xl text-slate-500 hover:bg-slate-100 transition-colors font-semibold text-sm"
             >
               <Settings size={20} className="shrink-0" />
               <span>Profil va Sozlamalar</span>
             </button>
             <button 
               onClick={handleLogout}
               className="w-full flex items-center gap-3 px-4 py-3 rounded-xl text-rose-500 hover:bg-rose-50 transition-colors font-semibold text-sm"
             >
               <LogOut size={20} className="shrink-0" />
               <span>Chiqish</span>
             </button>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col h-full min-w-0 overflow-hidden">
        {/* Header */}
        <header className="h-20 bg-white border-b border-slate-100 flex items-center justify-between px-6 shrink-0 sticky top-0 z-40">
          <div className="flex items-center gap-4">
            <button onClick={() => setSidebarOpen(true)} className="lg:hidden p-2 text-slate-500 hover:bg-slate-50 rounded-lg">
              <Menu size={24} />
            </button>
            <h2 className="text-lg font-bold text-slate-800 truncate">
              {location.pathname === '/' ? 'Fermer Dashboardi' : 
               location.pathname === '/disease' ? 'AI Kasallik Tahlili' : 
               location.pathname === '/forecast' ? 'Agro-Ensiklopediya' :
               location.pathname === '/recommendation' ? 'Qaror Qabul Qilish' : 
               location.pathname === '/profile' ? 'Profil Sozlamalari' : 'Dashboard'}
            </h2>
          </div>

          <div className="flex items-center gap-3 md:gap-4">
             <div className="hidden sm:flex items-center gap-2 bg-slate-50 px-4 py-2 rounded-xl border border-slate-100 relative">
                <MapPin size={14} className="text-emerald-600" />
                <button 
                  onClick={() => setShowRegionDropdown(!showRegionDropdown)}
                  className="text-xs font-black text-slate-600 uppercase tracking-tighter truncate max-w-[120px] flex items-center gap-1"
                >
                  {selectedRegion}
                  <ChevronDown size={12} />
                </button>
                {showRegionDropdown && (
                  <div className="absolute top-full right-0 mt-2 w-56 bg-white border border-slate-100 rounded-xl shadow-lg z-50 max-h-80 overflow-y-auto">
                    {regions.map((region) => (
                      <div
                        key={region}
                        className={`px-4 py-2 text-sm cursor-pointer hover:bg-slate-50 ${selectedRegion === region ? 'bg-emerald-50 text-emerald-600 font-bold' : 'text-slate-600'}`}
                        onClick={() => {
                          setSelectedRegion(region);
                          setShowRegionDropdown(false);
                        }}
                      >
                        {region}
                      </div>
                    ))}
                  </div>
                )}
             </div>
            <button className="p-2 text-slate-400 hover:text-emerald-600 transition relative">
              <Bell size={22} />
              <span className="absolute top-2 right-2 w-2 h-2 bg-rose-500 rounded-full border-2 border-white"></span>
            </button>
            <div className="h-8 w-px bg-slate-100 mx-1 md:mx-2"></div>
            <div className="flex items-center gap-3 cursor-pointer group relative" onClick={() => setShowUserMenu(!showUserMenu)}>
              <div className="hidden md:block text-right">
                <p className="text-sm font-bold text-slate-800 leading-none group-hover:text-emerald-600 transition">{username}</p>
                <p className="text-[10px] text-emerald-600 font-bold uppercase tracking-tighter mt-1">Premium Fermer</p>
              </div>
              <div className="w-10 h-10 rounded-2xl bg-emerald-100 border-2 border-white shadow-sm flex items-center justify-center text-emerald-700 font-black overflow-hidden shrink-0">
                <User size={20} />
              </div>
              {showUserMenu && (
                <div className="absolute top-full right-0 mt-2 w-64 bg-white border border-slate-100 rounded-2xl shadow-xl z-50 overflow-hidden">
                  <div className="p-4 bg-slate-50 border-b border-slate-100">
                    <p className="font-bold text-slate-800">{username}</p>
                    <p className="text-xs text-slate-500">user@example.com</p>
                  </div>
                  <button 
                    className="w-full flex items-center gap-3 px-4 py-3 text-slate-600 hover:bg-slate-50 transition text-sm font-semibold"
                    onClick={() => {
                      navigate('/profile');
                      setShowUserMenu(false);
                    }}
                  >
                    <Settings size={18} />
                    <span>Profil va Sozlamalar</span>
                  </button>
                  <div className="border-t border-slate-100"></div>
                  <button 
                    className="w-full flex items-center gap-3 px-4 py-3 text-rose-500 hover:bg-rose-50 transition text-sm font-semibold"
                    onClick={handleLogout}
                  >
                    <LogOut size={18} />
                    <span>Chiqish</span>
                  </button>
                </div>
              )}
            </div>
          </div>
        </header>

        {/* Dynamic Body */}
        <div className="flex-1 overflow-y-auto p-4 md:p-6 bg-slate-50">
          <div className="max-w-7xl mx-auto">
            <Routes>
              <Route path="/" element={<Dashboard region={selectedRegion} onRegionChange={setSelectedRegion} />} />
              <Route path="/disease" element={<DiseaseDetection />} />
              <Route path="/forecast" element={<YieldForecast />} />
              <Route path="/recommendation" element={<CropRecommendation region={selectedRegion} />} />
              <Route path="/profile" element={<ProfileSettings />} />
            </Routes>
          </div>
        </div>
      </div>

      {/* Mobile Backdrop */}
      {isSidebarOpen && (
        <div 
          className="fixed inset-0 bg-slate-900/40 z-40 lg:hidden backdrop-blur-sm animate-in fade-in duration-300"
          onClick={() => setSidebarOpen(false)}
        />
      )}
    </div>
  );
}

function App() {
  const [token, setToken] = useState(localStorage.getItem('token'));

  if (!token) {
    return <Login setToken={setToken} />;
  }

  return (
    <Router>
      <AppContent setToken={setToken} />
    </Router>
  );
}

export default App;
