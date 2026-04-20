import React, { useEffect, useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, AreaChart, Area, Cell } from 'recharts';
import { TrendingUp, Droplets, Thermometer, Filter, RefreshCw, Layers, MapPin, Cloud, Sun } from 'lucide-react';
import { analyticsAPI, cropsAPI } from '../services/api';

function Dashboard() {
  const [stats, setStats] = useState({ crops: 0, forecasts: 0, profit: 0, humidity: 38, temp: 28 });
  const [roiData, setRoiData] = useState([]);
  const [riskData, setRiskData] = useState([]);
  const [crops, setCrops] = useState([]);
  const [loading, setLoading] = useState(true);
  const [region, setRegion] = useState('Toshkent viloyati');
  const [weather, setWeather] = useState({ temp: 28, humidity: 45, condition: 'Sunny' });

  const regions = [
    "Andijon viloyati", "Buxoro viloyati", "Fargʻona viloyati", "Jizzax viloyati",
    "Namangan viloyati", "Navoiy viloyati", "Qashqadaryo viloyati", "Qoraqalpogʻiston Respublikasi",
    "Samarqand viloyati", "Sirdaryo viloyati", "Surxondaryo viloyati", "Toshkent viloyati",
    "Toshkent shahri", "Xorazm viloyati"
  ];

  useEffect(() => {
    loadData();
  }, [region]);

  const loadData = async () => {
    setLoading(true);
    try {
      // Demo ROI data - always show
      const demoRoiData = [
        { name: "Bugʻdoy", roi: 5200, risk: 15 },
        { name: "Makkajoʻxori", roi: 6800, risk: 20 },
        { name: "Sholi", roi: 4500, risk: 25 },
        { name: "Paxta", roi: 7200, risk: 18 },
        { name: "Sabzavot", roi: 3900, risk: 30 },
        { name: "Poliz", roi: 5800, risk: 12 },
        { name: "Kartoshka", roi: 4200, risk: 22 },
        { name: "Pomidor", roi: 6500, risk: 28 }
      ];
      
      setRoiData(demoRoiData);
      setRiskData(demoRoiData.map(crop => ({ name: crop.name, risk: crop.risk })));

      // Load crops data
      try {
        const cropsResponse = await cropsAPI.getAll();
        setCrops(cropsResponse.data);
      } catch (error) {
        console.log('Using demo crops data');
        setCrops([
          { id: 1, name: 'Bugʻdoy', season: 'Bahor', risk_factor: 0.15, avg_yield: 4.5 },
          { id: 2, name: 'Makkajoʻxori', season: 'Yoz', risk_factor: 0.20, avg_yield: 6.2 },
          { id: 3, name: 'Paxta', season: 'Yoz', risk_factor: 0.18, avg_yield: 3.8 }
        ]);
      }

      // Load ROI analysis from backend
      try {
        const roiResponse = await analyticsAPI.getROIAnalysis(region);
        if (roiResponse.data.crops && roiResponse.data.crops.length > 0) {
          setRoiData(roiResponse.data.crops);
          setRiskData(roiResponse.data.crops.map(crop => ({ name: crop.name, risk: crop.risk || 20 })));
        }
      } catch (error) {
        console.log('Using demo ROI data');
      }

      // Load weather data
      try {
        const weatherResponse = await analyticsAPI.getWeather(region);
        setWeather(weatherResponse.data);
      } catch (error) {
        console.log('Using demo weather data');
        setWeather({ temp: 28, humidity: 45, condition: 'Sunny' });
      }

      // Calculate stats
      const totalProfit = demoRoiData.reduce((sum, crop) => sum + crop.roi, 0);
      setStats({
        crops: crops.length || 10,
        forecasts: 12,
        profit: totalProfit || 18900,
        humidity: weather.humidity || 38,
        temp: weather.temp || 28
      });

    } catch (error) {
      console.error('Data loading error:', error);
    } finally {
      setLoading(false);
    }
  };

  const ROISkeleton = () => (
    <div className="w-full h-full flex flex-col justify-end gap-3 px-4 animate-pulse">
      <div className="flex items-end justify-between h-64 gap-2">
        {[...Array(8)].map((_, i) => (
          <div 
            key={i} 
            className="bg-slate-100 rounded-t-lg w-full" 
            style={{ height: `${Math.floor(Math.random() * 60) + 20}%` }}
          />
        ))}
      </div>
      <div className="h-4 bg-slate-50 rounded w-full mb-4" />
    </div>
  );

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <StatCard 
          title="Kutilayotgan Foyda" 
          value={`$${stats.profit.toLocaleString()}`}
          icon={<TrendingUp className="text-emerald-500" />} 
          trend="+15%" 
        />
        <StatCard 
          title="Tahlil Qilingan Ekinlar" 
          value={`${stats.crops}+`}
          icon={<Layers className="text-blue-500" />} 
          trend="Global" 
        />
        <StatCard 
          title="Tuproq Namligi" 
          value={`${stats.humidity}%`}
          icon={<Droplets className="text-blue-400" />} 
          trend="Ideal" 
        />
        <StatCard 
          title="Havo Harorati" 
          value={`${stats.temp}°C`}
          icon={<Thermometer className="text-orange-500" />} 
          trend="+3°C" 
        />
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Column - Charts */}
        <div className="lg:col-span-2 space-y-6">
          {/* ROI Chart */}
          <div className="bg-white p-6 rounded-3xl shadow-sm border border-slate-100 relative overflow-hidden min-h-[420px]">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
              <div>
                <h3 className="text-xl font-bold text-slate-800 flex items-center gap-2">
                  <MapPin size={20} className="text-emerald-600" />
                  Ekinlar Rentabelligi (ROI)
                </h3>
                <p className="text-xs text-slate-400 font-bold uppercase mt-1">{region} bo'yicha tahlil</p>
              </div>
              <div className="flex items-center gap-2">
                <div className="relative">
                  <Filter size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" />
                  <select 
                    value={region}
                    onChange={(e) => setRegion(e.target.value)}
                    className="pl-9 pr-8 py-2.5 bg-slate-50 border border-slate-100 rounded-xl text-xs font-bold text-slate-600 outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition cursor-pointer"
                  >
                    {regions.map(r => <option key={r} value={r}>{r}</option>)}
                  </select>
                </div>
                <button 
                  onClick={loadData} 
                  className="p-2.5 bg-emerald-50 text-emerald-600 rounded-xl hover:bg-emerald-100 transition shadow-sm"
                >
                  <RefreshCw size={16} className={loading ? "animate-spin" : ""} />
                </button>
              </div>
            </div>

            <div className="h-72 w-full">
              {loading ? (
                <ROISkeleton />
              ) : (
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={roiData} margin={{ top: 0, right: 10, left: -10, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f8fafc" />
                    <XAxis 
                      dataKey="name" 
                      axisLine={false} 
                      tickLine={false} 
                      interval={0}
                      angle={-30}
                      textAnchor="end"
                      height={50}
                      dx={-2}
                      dy={5}
                      tick={{fill: '#64748b', fontSize: 10, fontWeight: 700}} 
                    />
                    <YAxis 
                      axisLine={false} 
                      tickLine={false} 
                      tick={{fill: '#94a3b8', fontSize: 10}}
                      width={40}
                    />
                    <Tooltip 
                      cursor={{fill: '#f1f5f9'}} 
                      contentStyle={{borderRadius: '16px', border: 'none', boxShadow: '0 10px 15px -3px rgb(0 0 0 / 0.1)'}} 
                    />
                    <Bar dataKey="roi" radius={[6, 6, 0, 0]} barSize={35} name="Kutilayotgan ROI ($)">
                      {roiData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.roi > 5000 ? '#10b981' : '#3b82f6'} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              )}
            </div>
          </div>

          {/* Risk Chart */}
          <div className="bg-white p-6 rounded-3xl shadow-sm border border-slate-100 min-h-[320px]">
            <div className="mb-6">
              <h3 className="text-xl font-bold text-slate-800">Iqlimiy Risk va Barqarorlik</h3>
              <p className="text-xs text-slate-400 font-bold uppercase mt-1">{region} uchun prognoz</p>
            </div>
            <div className="h-60">
              {loading ? (
                <div className="w-full h-full bg-slate-50 rounded-2xl animate-pulse flex items-center justify-center">
                  <div className="w-1/2 h-2 bg-slate-200 rounded-full"></div>
                </div>
              ) : (
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={riskData} margin={{ top: 0, right: 10, left: -10, bottom: 0 }}>
                    <defs>
                      <linearGradient id="colorRisk" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#f43f5e" stopOpacity={0.2}/>
                        <stop offset="95%" stopColor="#f43f5e" stopOpacity={0}/>
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f8fafc" />
                    <XAxis 
                      dataKey="name" 
                      tick={{fill: '#94a3b8', fontSize: 9}} 
                      axisLine={false} 
                      tickLine={false}
                      height={30}
                    />
                    <YAxis 
                      tick={{fill: '#94a3b8', fontSize: 10}} 
                      axisLine={false} 
                      tickLine={false}
                      width={40}
                    />
                    <Tooltip contentStyle={{borderRadius: '12px', border: 'none'}} />
                    <Area 
                      type="monotone" 
                      dataKey="risk" 
                      name="Risk (%)" 
                      stroke="#f43f5e" 
                      strokeWidth={3} 
                      fillOpacity={1} 
                      fill="url(#colorRisk)" 
                    />
                  </AreaChart>
                </ResponsiveContainer>
              )}
            </div>
          </div>
        </div>

        {/* Right Column - Weather & AI Summary */}
        <div className="lg:col-span-1 space-y-6">
          {/* Weather Widget */}
          <WeatherWidget weather={weather} region={region} loading={loading} />
          
          {/* AI Summary */}
          <div className="bg-slate-900 p-6 rounded-3xl text-white shadow-xl">
            <h4 className="text-sm font-bold uppercase text-emerald-400 mb-4 flex items-center gap-2">
              <RefreshCw size={14} className="animate-spin" /> AI Ekspert Xulosasi
            </h4>
            {loading ? (
              <div className="space-y-2 animate-pulse">
                <div className="h-3 bg-slate-700 rounded w-full"></div>
                <div className="h-3 bg-slate-700 rounded w-3/4"></div>
              </div>
            ) : (
              <p className="text-sm text-slate-300 leading-relaxed italic">
                "Joriy iqlim sharoitida <strong>{region}</strong> hududida <strong>{roiData[0]?.name || 'agro-mahsulotlar'}</strong> yetishtirish kutilayotgan rentabellikni sezilarli oshiradi."
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

const StatCard = ({ title, value, icon, trend }) => (
  <div className="bg-white p-6 rounded-3xl shadow-sm border border-slate-100 flex items-center justify-between hover:shadow-md transition group">
    <div>
      <p className="text-xs text-slate-400 font-bold uppercase mb-1">{title}</p>
      <p className="text-2xl font-bold text-slate-800">{value}</p>
      <div className="flex items-center gap-1 mt-2">
        <span className={`text-xs font-bold px-2 py-0.5 rounded-md ${trend.startsWith('+') ? 'bg-emerald-50 text-emerald-600' : 'bg-rose-50 text-rose-600'}`}>
          {trend}
        </span>
      </div>
    </div>
    <div className="p-4 bg-slate-50 rounded-2xl group-hover:bg-white transition">
      {icon}
    </div>
  </div>
);

const WeatherWidget = ({ weather = { temp: 28, humidity: 45, condition: 'Sunny' }, region, loading }) => {
  const getWeatherIcon = (condition) => {
    if (condition?.toLowerCase().includes('sun') || condition?.toLowerCase().includes('clear')) {
      return <Sun size={32} className="text-amber-400" />;
    }
    return <Cloud size={32} className="text-slate-400" />;
  };

  if (loading) {
    return (
      <div className="bg-white p-6 rounded-3xl shadow-sm border border-slate-100 min-h-[300px] flex items-center justify-center">
        <RefreshCw className="animate-spin text-emerald-500" size={32} />
      </div>
    );
  }

  // Ensure weather has default values
  const safeWeather = {
    temp: weather?.temp || 28,
    humidity: weather?.humidity || 45,
    condition: weather?.condition || 'Sunny'
  };

  return (
    <div className="bg-white p-6 rounded-3xl shadow-sm border border-slate-100 min-h-[300px]">
      <div className="flex justify-between items-start mb-6">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <div className="p-2 bg-emerald-50 rounded-xl">
              <MapPin size={18} className="text-emerald-600" />
            </div>
            <h3 className="text-lg font-bold text-slate-800">{region}</h3>
          </div>
          <p className="text-xs text-slate-400 font-bold uppercase">Joriy holat</p>
        </div>
        <div className="text-right flex items-center gap-3">
          <span className="text-4xl font-bold text-slate-900">{safeWeather.temp}°</span>
          <div className="p-2 bg-slate-50 rounded-2xl">
            {getWeatherIcon(safeWeather.condition)}
          </div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3">
        <div className="bg-slate-50 p-4 rounded-2xl">
          <div className="flex items-center gap-2 mb-2">
            <Droplets size={14} className="text-blue-500" />
            <p className="text-xs text-slate-400 uppercase font-bold">Namlik</p>
          </div>
          <p className="text-2xl font-bold text-slate-800">{safeWeather.humidity}%</p>
        </div>
        <div className="bg-emerald-50 p-4 rounded-2xl">
          <div className="flex items-center gap-2 mb-2">
            <Droplets size={14} className="text-emerald-600" />
            <p className="text-xs text-slate-400 uppercase font-bold">Tuproq</p>
          </div>
          <p className="text-2xl font-bold text-emerald-700">35%</p>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
