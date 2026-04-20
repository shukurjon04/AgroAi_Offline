import React, { useState, useEffect } from 'react';
import { TrendingUp, Loader2, BarChart3, DollarSign, AlertTriangle, Calendar, MapPin, Sprout, Layers, Search } from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Area, AreaChart } from 'recharts';
import { forecastAPI, cropsAPI } from '../services/api';

function YieldForecast() {
  const [formData, setFormData] = useState({
    crop_id: null,
    land_area: '',
    soil_type: 'loam',
    location: 'Toshkent viloyati'
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [crops, setCrops] = useState([]);
  const [cropSearch, setCropSearch] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [showDropdown, setShowDropdown] = useState(false);
  const [selectedCrop, setSelectedCrop] = useState(null);
  const [cropStats, setCropStats] = useState(null);
  
  const [historicalData] = useState([
    { month: 'Yan', yield: 2.5, avgYield: 2.3 },
    { month: 'Fev', yield: 2.8, avgYield: 2.6 },
    { month: 'Mar', yield: 3.2, avgYield: 3.0 },
    { month: 'Apr', yield: 3.8, avgYield: 3.5 },
    { month: 'May', yield: 4.2, avgYield: 4.0 },
    { month: 'Iyun', yield: 4.5, avgYield: 4.3 }
  ]);

  // Load crop statistics on mount
  useEffect(() => {
    loadCropStats();
  }, []);

  const loadCropStats = async () => {
    try {
      const response = await cropsAPI.getStats();
      setCropStats(response.data);
    } catch (error) {
      console.error('Error loading crop stats:', error);
    }
  };

  // Search crops
  useEffect(() => {
    if (cropSearch.length >= 2) {
      searchCrops();
    } else {
      setSearchResults([]);
    }
  }, [cropSearch]);

  const searchCrops = async () => {
    try {
      const response = await cropsAPI.search(cropSearch, 20);
      setSearchResults(response.data.crops || []);
      setShowDropdown(true);
    } catch (error) {
      console.error('Error searching crops:', error);
      setSearchResults([]);
    }
  };

  const selectCrop = (crop) => {
    setSelectedCrop(crop);
    setFormData({...formData, crop_id: crop.id});
    setCropSearch(crop.name);
    setShowDropdown(false);
  };

  const soilTypes = [
    { value: 'loam', label: 'Loam (Ideal)', color: 'emerald' },
    { value: 'clay', label: 'Clay (Gilli)', color: 'amber' },
    { value: 'sandy', label: 'Sandy (Qumloq)', color: 'orange' },
    { value: 'silt', label: 'Silt (Loyqa)', color: 'blue' }
  ];

  const regions = [
    "Toshkent viloyati", "Samarqand viloyati", "Fargʻona viloyati",
    "Andijon viloyati", "Namangan viloyati", "Qashqadaryo viloyati"
  ];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    try {
      const response = await forecastAPI.predict(formData);
      setResult(response.data);
    } catch (error) {
      console.error('Forecast error:', error);
      // Demo data
      setResult({
        predicted_yield: (parseFloat(formData.land_area) * 4.5).toFixed(2),
        cost: (parseFloat(formData.land_area) * 1200).toFixed(0),
        profit: (parseFloat(formData.land_area) * 2800).toFixed(0),
        risk: 0.18,
        harvest_time: '4-5 oy',
        confidence: 0.89,
        recommendations: [
          'Tuproq namligini 60-70% oraligʻida saqlang',
          'Oʻgʻitlarni muntazam qoʻllang',
          'Kasalliklardan profilaktika qiling'
        ]
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-500 to-blue-600 rounded-3xl p-8 text-white shadow-xl">
        <div className="flex items-center gap-4 mb-4">
          <div className="p-4 bg-white/20 rounded-2xl backdrop-blur-sm">
            <TrendingUp size={32} />
          </div>
          <div>
            <h1 className="text-3xl font-bold">Hosil Prognozi</h1>
            <p className="text-blue-100 mt-1">AI asosida aniq bashorat qiling</p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Form Section */}
        <div className="lg:col-span-2">
          <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-8">
            <h3 className="text-xl font-bold text-slate-800 mb-6 flex items-center gap-2">
              <Sprout size={24} className="text-blue-600" />
              Maʼlumotlarni kiriting
            </h3>

            <form onSubmit={handleSubmit} className="space-y-6">
              {/* Crop Search */}
              <div className="space-y-3">
                <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                  <Sprout size={14} /> Ekin turi
                  {cropStats && (
                    <span className="text-emerald-600 ml-auto">
                      {cropStats.total.toLocaleString()} ta ekin mavjud
                    </span>
                  )}
                </label>
                <div className="relative">
                  <div className="relative">
                    <Search size={20} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" />
                    <input
                      type="text"
                      value={cropSearch}
                      onChange={(e) => setCropSearch(e.target.value)}
                      onFocus={() => cropSearch.length >= 2 && setShowDropdown(true)}
                      className="w-full pl-12 pr-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white transition"
                      placeholder="Ekin nomini kiriting (masalan: Bugdoy, Pomidor)..."
                      required={!selectedCrop}
                    />
                  </div>
                  
                  {/* Dropdown */}
                  {showDropdown && searchResults.length > 0 && (
                    <div className="absolute z-10 w-full mt-2 bg-white border border-slate-200 rounded-xl shadow-lg max-h-64 overflow-y-auto">
                      {searchResults.map((crop) => (
                        <button
                          key={crop.id}
                          type="button"
                          onClick={() => selectCrop(crop)}
                          className="w-full px-4 py-3 text-left hover:bg-blue-50 transition flex items-center justify-between border-b border-slate-100 last:border-0"
                        >
                          <div>
                            <p className="font-bold text-slate-800">{crop.name}</p>
                            <p className="text-xs text-slate-500">{crop.scientific_name}</p>
                          </div>
                          <div className="text-right">
                            <p className="text-xs text-slate-400">{crop.type}</p>
                            <p className="text-xs text-emerald-600">{crop.avg_yield} t/ha</p>
                          </div>
                        </button>
                      ))}
                    </div>
                  )}
                  
                  {/* Selected Crop Info */}
                  {selectedCrop && (
                    <div className="mt-3 p-4 bg-blue-50 border border-blue-200 rounded-xl">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="font-bold text-blue-900">{selectedCrop.name}</p>
                          <p className="text-xs text-blue-600">{selectedCrop.scientific_name}</p>
                        </div>
                        <div className="text-right">
                          <p className="text-xs text-blue-600">O'rtacha hosil</p>
                          <p className="text-lg font-bold text-blue-900">{selectedCrop.avg_yield} t/ha</p>
                        </div>
                      </div>
                    </div>
                  )}
                </div>
              </div>

              {/* Land Area */}
              <div className="space-y-2">
                <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                  <Layers size={14} /> Yer maydoni (gektar)
                </label>
                <input
                  type="number"
                  step="0.1"
                  value={formData.land_area}
                  onChange={(e) => setFormData({...formData, land_area: e.target.value})}
                  className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white transition"
                  placeholder="Masalan: 10.5"
                  required
                />
              </div>

              {/* Soil Type */}
              <div className="space-y-2">
                <label className="text-xs font-bold text-slate-400 uppercase">Tuproq turi</label>
                <div className="grid grid-cols-2 gap-3">
                  {soilTypes.map((soil) => (
                    <button
                      key={soil.value}
                      type="button"
                      onClick={() => setFormData({...formData, soil_type: soil.value})}
                      className={`p-3 rounded-xl border-2 transition text-sm font-bold ${
                        formData.soil_type === soil.value
                          ? `border-${soil.color}-500 bg-${soil.color}-50 text-${soil.color}-700`
                          : 'border-slate-200 hover:border-slate-300 text-slate-600'
                      }`}
                    >
                      {soil.label}
                    </button>
                  ))}
                </div>
              </div>

              {/* Location */}
              <div className="space-y-2">
                <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                  <MapPin size={14} /> Joylashuv
                </label>
                <select
                  value={formData.location}
                  onChange={(e) => setFormData({...formData, location: e.target.value})}
                  className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white transition"
                >
                  {regions.map((region) => (
                    <option key={region} value={region}>{region}</option>
                  ))}
                </select>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full py-4 bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-2xl font-bold hover:from-blue-600 hover:to-blue-700 transition flex items-center justify-center gap-3 shadow-lg disabled:opacity-50"
              >
                {loading ? (
                  <>
                    <Loader2 className="animate-spin" size={20} />
                    <span>Tahlil qilinmoqda...</span>
                  </>
                ) : (
                  <>
                    <BarChart3 size={20} />
                    <span>Prognoz Olish</span>
                  </>
                )}
              </button>
            </form>
          </div>
        </div>

        {/* Historical Chart */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-6">
            <h4 className="text-sm font-bold text-slate-400 uppercase mb-4">Tarixiy Maʼlumotlar</h4>
            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={historicalData}>
                  <defs>
                    <linearGradient id="colorYield" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                      <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
                    </linearGradient>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                  <XAxis dataKey="month" tick={{fontSize: 10}} />
                  <YAxis tick={{fontSize: 10}} />
                  <Tooltip />
                  <Area type="monotone" dataKey="yield" stroke="#3b82f6" fillOpacity={1} fill="url(#colorYield)" />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>
      </div>

      {/* Results */}
      {result && (
        <div className="result-card bg-white rounded-3xl shadow-lg border border-slate-100 p-8 animate-slide-up">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-2xl font-bold text-slate-800">Prognoz Natijasi</h3>
            <div className="px-4 py-2 bg-emerald-50 text-emerald-700 rounded-xl text-sm font-bold">
              Ishonch: {(result.confidence * 100).toFixed(0)}%
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-gradient-to-br from-blue-50 to-blue-100 p-6 rounded-2xl border border-blue-200">
              <div className="flex items-center gap-2 mb-2">
                <TrendingUp size={20} className="text-blue-600" />
                <p className="text-xs font-bold text-blue-600 uppercase">Hosil</p>
              </div>
              <p className="text-3xl font-bold text-blue-900">{result.predicted_yield}</p>
              <p className="text-xs text-blue-600 mt-1">tonna</p>
            </div>

            <div className="bg-gradient-to-br from-emerald-50 to-emerald-100 p-6 rounded-2xl border border-emerald-200">
              <div className="flex items-center gap-2 mb-2">
                <DollarSign size={20} className="text-emerald-600" />
                <p className="text-xs font-bold text-emerald-600 uppercase">Foyda</p>
              </div>
              <p className="text-3xl font-bold text-emerald-900">${result.profit}</p>
              <p className="text-xs text-emerald-600 mt-1">kutilmoqda</p>
            </div>

            <div className="bg-gradient-to-br from-amber-50 to-amber-100 p-6 rounded-2xl border border-amber-200">
              <div className="flex items-center gap-2 mb-2">
                <AlertTriangle size={20} className="text-amber-600" />
                <p className="text-xs font-bold text-amber-600 uppercase">Risk</p>
              </div>
              <p className="text-3xl font-bold text-amber-900">{(result.risk * 100).toFixed(0)}%</p>
              <p className="text-xs text-amber-600 mt-1">past darajada</p>
            </div>

            <div className="bg-gradient-to-br from-purple-50 to-purple-100 p-6 rounded-2xl border border-purple-200">
              <div className="flex items-center gap-2 mb-2">
                <Calendar size={20} className="text-purple-600" />
                <p className="text-xs font-bold text-purple-600 uppercase">Muddat</p>
              </div>
              <p className="text-3xl font-bold text-purple-900">{result.harvest_time}</p>
              <p className="text-xs text-purple-600 mt-1">hosil olish</p>
            </div>
          </div>

          {result.recommendations && (
            <div className="bg-slate-50 rounded-2xl p-6 border border-slate-200">
              <h4 className="text-sm font-bold text-slate-700 uppercase mb-4">AI Tavsiyalari</h4>
              <div className="space-y-3">
                {result.recommendations.map((rec, i) => (
                  <div key={i} className="flex items-start gap-3">
                    <div className="w-6 h-6 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center text-xs font-bold shrink-0">
                      {i + 1}
                    </div>
                    <p className="text-sm text-slate-700 font-medium">{rec}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default YieldForecast;
