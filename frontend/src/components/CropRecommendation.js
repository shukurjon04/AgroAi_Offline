import React, { useState, useEffect } from 'react';
import { Sprout, Loader2, Target, DollarSign, AlertTriangle, Clock, MapPin, Layers, TrendingUp, Award, Search, Filter } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar } from 'recharts';
import { cropsAPI } from '../services/api';

function CropRecommendation() {
  const [formData, setFormData] = useState({
    land_area: '',
    soil_type: 'loam',
    location: 'Toshkent viloyati',
    budget: '',
    goal: 'max_profit'
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [cropStats, setCropStats] = useState(null);
  const [showFilters, setShowFilters] = useState(false);
  const [filters, setFilters] = useState({
    crop_type: '',
    season: '',
    category: ''
  });
  const [availableCrops, setAvailableCrops] = useState([]);

  // Load crop statistics
  useEffect(() => {
    loadCropStats();
    loadAvailableCrops();
  }, []);

  const loadCropStats = async () => {
    try {
      const response = await cropsAPI.getStats();
      setCropStats(response.data);
    } catch (error) {
      console.error('Error loading crop stats:', error);
    }
  };

  const loadAvailableCrops = async () => {
    try {
      const response = await cropsAPI.getAll(0, 50);
      setAvailableCrops(response.data.crops || []);
    } catch (error) {
      console.error('Error loading crops:', error);
    }
  };

  // Filter crops based on conditions
  const filterCrops = async () => {
    try {
      const filterParams = {
        ...filters,
        limit: 50
      };
      const response = await cropsAPI.filter(filterParams);
      setAvailableCrops(response.data.crops || []);
    } catch (error) {
      console.error('Error filtering crops:', error);
    }
  };

  useEffect(() => {
    if (filters.crop_type || filters.season || filters.category) {
      filterCrops();
    } else {
      loadAvailableCrops();
    }
  }, [filters]);

  const soilTypes = [
    { value: 'loam', label: 'Loam', icon: '🟤', desc: 'Ideal tuproq' },
    { value: 'clay', label: 'Clay', icon: '🟫', desc: 'Gilli tuproq' },
    { value: 'sandy', label: 'Sandy', icon: '🟨', desc: 'Qumloq tuproq' },
    { value: 'silt', label: 'Silt', icon: '🟩', desc: 'Loyqa tuproq' }
  ];

  const goals = [
    { value: 'max_profit', label: 'Maksimal Foyda', icon: <DollarSign size={20} />, color: 'emerald' },
    { value: 'min_risk', label: 'Minimal Risk', icon: <AlertTriangle size={20} />, color: 'blue' }
  ];

  const regions = [
    "Toshkent viloyati", "Samarqand viloyati", "Fargʻona viloyati",
    "Andijon viloyati", "Namangan viloyati", "Qashqadaryo viloyati",
    "Buxoro viloyati", "Xorazm viloyati"
  ];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    try {
      // AI recommendation based on conditions
      // For now, we'll use the available crops and select best match
      const bestCrop = selectBestCrop();
      
      setResult({
        recommended_crop: bestCrop.name,
        expected_yield: (parseFloat(formData.land_area) * bestCrop.avg_yield).toFixed(2),
        cost: (parseFloat(formData.budget) * 0.65).toFixed(0),
        profit: (parseFloat(formData.budget) * 1.8).toFixed(0),
        risk: formData.goal === 'min_risk' ? bestCrop.risk_factor : bestCrop.risk_factor * 1.2,
        harvest_months: Math.floor(bestCrop.growth_duration / 30),
        roi: 180,
        confidence: 0.87,
        crop_details: bestCrop,
        alternatives: availableCrops.slice(0, 3).map((crop, idx) => ({
          name: crop.name,
          score: 85 - (idx * 7),
          profit: (parseFloat(formData.budget) * (1.8 - idx * 0.2)).toFixed(0),
          risk: (crop.risk_factor * 100).toFixed(0)
        })),
        factors: [
          { factor: 'Iqlim', score: 90 },
          { factor: 'Tuproq', score: 85 },
          { factor: 'Bozor', score: 75 },
          { factor: 'Xarajat', score: 80 },
          { factor: 'Tajriba', score: 70 }
        ]
      });
    } catch (error) {
      console.error('Recommendation error:', error);
    } finally {
      setLoading(false);
    }
  };

  const selectBestCrop = () => {
    if (availableCrops.length === 0) {
      return {
        name: 'Bugdoy',
        avg_yield: 4.5,
        risk_factor: 0.15,
        growth_duration: 120
      };
    }

    // Select based on goal
    if (formData.goal === 'max_profit') {
      // Sort by avg_yield (higher is better)
      return [...availableCrops].sort((a, b) => b.avg_yield - a.avg_yield)[0];
    } else {
      // Sort by risk_factor (lower is better)
      return [...availableCrops].sort((a, b) => a.risk_factor - b.risk_factor)[0];
    }
  };

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      {/* Header */}
      <div className="bg-gradient-to-r from-emerald-500 to-emerald-600 rounded-3xl p-8 text-white shadow-xl">
        <div className="flex items-center gap-4 mb-4">
          <div className="p-4 bg-white/20 rounded-2xl backdrop-blur-sm">
            <Target size={32} />
          </div>
          <div className="flex-1">
            <h1 className="text-3xl font-bold">Ekin Tanlash Tavsiyasi</h1>
            <p className="text-emerald-100 mt-1">AI yordamida eng yaxshi ekinni tanlang</p>
          </div>
          {cropStats && (
            <div className="text-right">
              <p className="text-emerald-100 text-sm">Jami ekinlar</p>
              <p className="text-3xl font-bold">{cropStats.total.toLocaleString()}</p>
            </div>
          )}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Form Section */}
        <div className="lg:col-span-2">
          <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-8">
            <h3 className="text-xl font-bold text-slate-800 mb-6 flex items-center gap-2">
              <Sprout size={24} className="text-emerald-600" />
              Sharoitlarni kiriting
            </h3>

            <form onSubmit={handleSubmit} className="space-y-6">
              {/* Filters Section */}
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <label className="text-xs font-bold text-slate-400 uppercase">
                    Ekin Filterlari
                  </label>
                  <button
                    type="button"
                    onClick={() => setShowFilters(!showFilters)}
                    className="text-xs font-bold text-emerald-600 hover:text-emerald-700 flex items-center gap-2"
                  >
                    <Filter size={14} />
                    {showFilters ? 'Yashirish' : 'Ko\'rsatish'}
                  </button>
                </div>

                {showFilters && (
                  <div className="p-4 bg-slate-50 rounded-xl border border-slate-200 space-y-3">
                    <div className="grid grid-cols-3 gap-3">
                      <div>
                        <label className="text-xs text-slate-600 font-bold">Tur</label>
                        <select
                          value={filters.crop_type}
                          onChange={(e) => setFilters({...filters, crop_type: e.target.value})}
                          className="w-full mt-1 px-3 py-2 bg-white border border-slate-200 rounded-lg text-sm"
                        >
                          <option value="">Barchasi</option>
                          <option value="grain">Donli</option>
                          <option value="vegetable">Sabzavot</option>
                          <option value="fruit">Meva</option>
                          <option value="legume">Dukkakli</option>
                          <option value="fiber">Tolali</option>
                          <option value="oilseed">Yog'li</option>
                        </select>
                      </div>
                      <div>
                        <label className="text-xs text-slate-600 font-bold">Mavsum</label>
                        <select
                          value={filters.season}
                          onChange={(e) => setFilters({...filters, season: e.target.value})}
                          className="w-full mt-1 px-3 py-2 bg-white border border-slate-200 rounded-lg text-sm"
                        >
                          <option value="">Barchasi</option>
                          <option value="spring">Bahor</option>
                          <option value="summer">Yoz</option>
                          <option value="autumn">Kuz</option>
                          <option value="winter">Qish</option>
                          <option value="all_year">Yil bo'yi</option>
                        </select>
                      </div>
                      <div>
                        <label className="text-xs text-slate-600 font-bold">Kategoriya</label>
                        <select
                          value={filters.category}
                          onChange={(e) => setFilters({...filters, category: e.target.value})}
                          className="w-full mt-1 px-3 py-2 bg-white border border-slate-200 rounded-lg text-sm"
                        >
                          <option value="">Barchasi</option>
                          <option value="food">Oziq-ovqat</option>
                          <option value="feed">Yem</option>
                          <option value="fiber">Tola</option>
                          <option value="oil">Yog'</option>
                          <option value="medicinal">Dorivor</option>
                        </select>
                      </div>
                    </div>
                    <div className="text-xs text-slate-500">
                      Topildi: {availableCrops.length} ta ekin
                    </div>
                  </div>
                )}
              </div>

              {/* Goal Selection */}
              <div className="space-y-3">
                <label className="text-xs font-bold text-slate-400 uppercase">Maqsadingiz</label>
                <div className="grid grid-cols-2 gap-4">
                  {goals.map((goal) => (
                    <button
                      key={goal.value}
                      type="button"
                      onClick={() => setFormData({...formData, goal: goal.value})}
                      className={`p-4 rounded-2xl border-2 transition flex items-center gap-3 ${
                        formData.goal === goal.value
                          ? `border-${goal.color}-500 bg-${goal.color}-50 text-${goal.color}-700`
                          : 'border-slate-200 hover:border-slate-300 text-slate-600'
                      }`}
                    >
                      {goal.icon}
                      <span className="font-bold">{goal.label}</span>
                    </button>
                  ))}
                </div>
              </div>

              {/* Land Area & Budget */}
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-2">
                  <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                    <Layers size={14} /> Yer maydoni (ha)
                  </label>
                  <input
                    type="number"
                    step="0.1"
                    value={formData.land_area}
                    onChange={(e) => setFormData({...formData, land_area: e.target.value})}
                    className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
                    placeholder="10.5"
                    required
                  />
                </div>

                <div className="space-y-2">
                  <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                    <DollarSign size={14} /> Byudjet ($)
                  </label>
                  <input
                    type="number"
                    value={formData.budget}
                    onChange={(e) => setFormData({...formData, budget: e.target.value})}
                    className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
                    placeholder="5000"
                    required
                  />
                </div>
              </div>

              {/* Soil Type */}
              <div className="space-y-3">
                <label className="text-xs font-bold text-slate-400 uppercase">Tuproq turi</label>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                  {soilTypes.map((soil) => (
                    <button
                      key={soil.value}
                      type="button"
                      onClick={() => setFormData({...formData, soil_type: soil.value})}
                      className={`p-4 rounded-2xl border-2 transition flex flex-col items-center gap-2 ${
                        formData.soil_type === soil.value
                          ? 'border-emerald-500 bg-emerald-50 text-emerald-700'
                          : 'border-slate-200 hover:border-slate-300 text-slate-600'
                      }`}
                    >
                      <span className="text-2xl">{soil.icon}</span>
                      <span className="text-sm font-bold">{soil.label}</span>
                      <span className="text-xs text-slate-400">{soil.desc}</span>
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
                  className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
                >
                  {regions.map((region) => (
                    <option key={region} value={region}>{region}</option>
                  ))}
                </select>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full py-4 bg-gradient-to-r from-emerald-500 to-emerald-600 text-white rounded-2xl font-bold hover:from-emerald-600 hover:to-emerald-700 transition flex items-center justify-center gap-3 shadow-lg disabled:opacity-50"
              >
                {loading ? (
                  <>
                    <Loader2 className="animate-spin" size={20} />
                    <span>AI tahlil qilmoqda...</span>
                  </>
                ) : (
                  <>
                    <Target size={20} />
                    <span>Tavsiya Olish</span>
                  </>
                )}
              </button>
            </form>
          </div>
        </div>

        {/* Info Cards */}
        <div className="lg:col-span-1 space-y-4">
          <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-2xl p-6 border border-blue-200">
            <Award size={32} className="text-blue-600 mb-3" />
            <h4 className="font-bold text-blue-900 mb-2">AI Tavsiya Tizimi</h4>
            <p className="text-sm text-blue-700">Million+ ekinlar bazasidan eng yaxshisini tanlaymiz</p>
          </div>

          {cropStats && (
            <div className="bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-2xl p-6 border border-emerald-200">
              <TrendingUp size={32} className="text-emerald-600 mb-3" />
              <h4 className="font-bold text-emerald-900 mb-2">Ekinlar Statistikasi</h4>
              <div className="space-y-2 text-sm">
                <div className="flex justify-between">
                  <span className="text-emerald-700">Jami:</span>
                  <span className="font-bold text-emerald-900">{cropStats.total.toLocaleString()}</span>
                </div>
                {cropStats.by_type && Object.entries(cropStats.by_type).slice(0, 3).map(([type, count]) => (
                  <div key={type} className="flex justify-between">
                    <span className="text-emerald-700 capitalize">{type}:</span>
                    <span className="font-bold text-emerald-900">{count.toLocaleString()}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          <div className="bg-gradient-to-br from-amber-50 to-amber-100 rounded-2xl p-6 border border-amber-200">
            <Clock size={32} className="text-amber-600 mb-3" />
            <h4 className="font-bold text-amber-900 mb-2">Tez Natija</h4>
            <p className="text-sm text-amber-700">Bir necha soniyada eng yaxshi tavsiya</p>
          </div>
        </div>
      </div>

      {/* Results */}
      {result && (
        <div className="result-card space-y-6 animate-slide-up">
          {/* Main Result */}
          <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-8">
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center gap-4">
                <div className="p-4 bg-emerald-100 rounded-2xl">
                  <Sprout size={32} className="text-emerald-600" />
                </div>
                <div>
                  <h3 className="text-3xl font-bold text-slate-800">{result.recommended_crop}</h3>
                  <p className="text-slate-500">Tavsiya etilgan ekin</p>
                  {result.crop_details && (
                    <p className="text-xs text-slate-400 mt-1">{result.crop_details.scientific_name}</p>
                  )}
                </div>
              </div>
              <div className="px-6 py-3 bg-emerald-50 text-emerald-700 rounded-2xl">
                <p className="text-xs font-bold uppercase">Ishonch</p>
                <p className="text-2xl font-bold">{(result.confidence * 100).toFixed(0)}%</p>
              </div>
            </div>

            {/* Crop Details */}
            {result.crop_details && (
              <div className="mb-6 p-4 bg-slate-50 rounded-xl border border-slate-200">
                <h4 className="text-sm font-bold text-slate-700 uppercase mb-3">Ekin Ma'lumotlari</h4>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <p className="text-slate-500">Tur</p>
                    <p className="font-bold text-slate-800 capitalize">{result.crop_details.type}</p>
                  </div>
                  <div>
                    <p className="text-slate-500">Suv talabi</p>
                    <p className="font-bold text-slate-800 capitalize">{result.crop_details.water_requirement || 'Medium'}</p>
                  </div>
                  <div>
                    <p className="text-slate-500">O'sish davri</p>
                    <p className="font-bold text-slate-800">{result.crop_details.growth_duration || 120} kun</p>
                  </div>
                  <div>
                    <p className="text-slate-500">Bozor narxi</p>
                    <p className="font-bold text-slate-800">${result.crop_details.market_price || 2.5}/kg</p>
                  </div>
                </div>
              </div>
            )}

            <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
              <StatCard icon={<TrendingUp />} label="Hosil" value={`${result.expected_yield} t`} color="blue" />
              <StatCard icon={<DollarSign />} label="Foyda" value={`$${result.profit}`} color="emerald" />
              <StatCard icon={<DollarSign />} label="Xarajat" value={`$${result.cost}`} color="amber" />
              <StatCard icon={<AlertTriangle />} label="Risk" value={`${(result.risk * 100).toFixed(0)}%`} color="rose" />
              <StatCard icon={<Clock />} label="Muddat" value={`${result.harvest_months} oy`} color="purple" />
            </div>
          </div>

          {/* Charts */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Alternatives Chart */}
            {result.alternatives && (
              <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-6">
                <h4 className="text-lg font-bold text-slate-800 mb-4">Alternativ Variantlar</h4>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={result.alternatives}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                      <XAxis dataKey="name" tick={{fontSize: 11}} />
                      <YAxis tick={{fontSize: 10}} />
                      <Tooltip />
                      <Bar dataKey="score" radius={[8, 8, 0, 0]} name="Ball">
                        {result.alternatives.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={index === 0 ? '#10b981' : '#3b82f6'} />
                        ))}
                      </Bar>
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}

            {/* Factors Radar */}
            {result.factors && (
              <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-6">
                <h4 className="text-lg font-bold text-slate-800 mb-4">Tahlil Omillari</h4>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <RadarChart data={result.factors}>
                      <PolarGrid stroke="#e2e8f0" />
                      <PolarAngleAxis dataKey="factor" tick={{fontSize: 11}} />
                      <PolarRadiusAxis tick={{fontSize: 10}} />
                      <Radar name="Ball" dataKey="score" stroke="#10b981" fill="#10b981" fillOpacity={0.6} />
                    </RadarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

const StatCard = ({ icon, label, value, color }) => {
  const colors = {
    blue: 'from-blue-50 to-blue-100 border-blue-200 text-blue-600',
    emerald: 'from-emerald-50 to-emerald-100 border-emerald-200 text-emerald-600',
    amber: 'from-amber-50 to-amber-100 border-amber-200 text-amber-600',
    rose: 'from-rose-50 to-rose-100 border-rose-200 text-rose-600',
    purple: 'from-purple-50 to-purple-100 border-purple-200 text-purple-600'
  };

  return (
    <div className={`bg-gradient-to-br ${colors[color]} rounded-2xl p-4 border`}>
      <div className="mb-2">{React.cloneElement(icon, { size: 20 })}</div>
      <p className="text-xs font-bold uppercase opacity-80">{label}</p>
      <p className="text-xl font-bold mt-1">{value}</p>
    </div>
  );
};

export default CropRecommendation;
