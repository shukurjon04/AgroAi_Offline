import React, { useState } from 'react';
import { User, Mail, Phone, MapPin, Bell, Shield, Save, Camera } from 'lucide-react';

function ProfileSettings() {
  const [profileData, setProfileData] = useState({
    name: 'Google',
    familiya: 'User',
    phone: '',
    email: 'user@google.com',
    location: 'O\'zbekiston'
  });

  const [notifications, setNotifications] = useState({
    email: true,
    sms: false,
    push: true
  });

  const handleSave = () => {
    // Save to localStorage or API
    localStorage.setItem('username', profileData.name);
    alert('Ma\'lumotlaringiz saqlandi!');
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      {/* Header */}
      <div className="bg-gradient-to-r from-emerald-500 to-emerald-600 rounded-3xl p-8 text-white shadow-xl">
        <h1 className="text-3xl font-bold">Profil Sozlamalari</h1>
        <p className="text-emerald-100 mt-1">Shaxsiy ma'lumotlaringizni boshqaring</p>
      </div>

      {/* Profile Card */}
      <div className="bg-white rounded-3xl shadow-lg border border-slate-100 overflow-hidden">
        {/* Cover Image */}
        <div className="h-32 bg-gradient-to-r from-emerald-400 to-emerald-600 relative">
          <div className="absolute -bottom-16 left-8">
            <div className="w-32 h-32 bg-white rounded-full p-2 shadow-xl">
              <div className="w-full h-full bg-gradient-to-br from-emerald-400 to-emerald-600 rounded-full flex items-center justify-center text-white">
                <User size={48} />
              </div>
              <button className="absolute bottom-2 right-2 w-10 h-10 bg-white rounded-full shadow-lg flex items-center justify-center hover:bg-slate-50 transition">
                <Camera size={18} className="text-slate-600" />
              </button>
            </div>
          </div>
        </div>

        {/* Profile Info */}
        <div className="pt-20 px-8 pb-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Ism */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                <User size={14} /> Ism
              </label>
              <input
                type="text"
                value={profileData.name}
                onChange={(e) => setProfileData({...profileData, name: e.target.value})}
                className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
              />
            </div>

            {/* Familiya */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                <User size={14} /> Familiya
              </label>
              <input
                type="text"
                value={profileData.familiya}
                onChange={(e) => setProfileData({...profileData, familiya: e.target.value})}
                className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
              />
            </div>

            {/* Telefon */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                <Phone size={14} /> Telefon raqami
              </label>
              <input
                type="tel"
                value={profileData.phone}
                onChange={(e) => setProfileData({...profileData, phone: e.target.value})}
                placeholder="+998 90 123 45 67"
                className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
              />
            </div>

            {/* Email */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                <Mail size={14} /> Email
              </label>
              <input
                type="email"
                value={profileData.email}
                onChange={(e) => setProfileData({...profileData, email: e.target.value})}
                className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
              />
            </div>

            {/* Location */}
            <div className="space-y-2 md:col-span-2">
              <label className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                <MapPin size={14} /> Joylashuv
              </label>
              <input
                type="text"
                value={profileData.location}
                onChange={(e) => setProfileData({...profileData, location: e.target.value})}
                className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl outline-none focus:ring-2 focus:ring-emerald-500 focus:bg-white transition"
              />
            </div>
          </div>

          {/* Ma'lumotlaringiz xavfsiz saqlandi */}
          <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-xl flex items-center gap-3">
            <Shield size={20} className="text-blue-600" />
            <p className="text-sm text-blue-700 font-medium">
              Ma'lumotlaringiz xavfsiz saqlandi
            </p>
          </div>

          {/* Save Button */}
          <button
            onClick={handleSave}
            className="mt-6 w-full py-4 bg-gradient-to-r from-emerald-500 to-emerald-600 text-white rounded-2xl font-bold hover:from-emerald-600 hover:to-emerald-700 transition flex items-center justify-center gap-3 shadow-lg"
          >
            <Save size={20} />
            <span>Saqlash</span>
          </button>
        </div>
      </div>

      {/* Notifications Settings */}
      <div className="bg-white rounded-3xl shadow-lg border border-slate-100 p-8">
        <div className="flex items-center gap-3 mb-6">
          <Bell size={24} className="text-emerald-600" />
          <h3 className="text-xl font-bold text-slate-800">Bildirishnomalar</h3>
        </div>

        <div className="space-y-4">
          <div className="flex items-center justify-between p-4 bg-slate-50 rounded-xl">
            <div>
              <p className="font-bold text-slate-800">Email bildirishnomalar</p>
              <p className="text-sm text-slate-500">Yangiliklar va takliflar</p>
            </div>
            <label className="relative inline-flex items-center cursor-pointer">
              <input
                type="checkbox"
                checked={notifications.email}
                onChange={(e) => setNotifications({...notifications, email: e.target.checked})}
                className="sr-only peer"
              />
              <div className="w-11 h-6 bg-slate-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-emerald-300 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-emerald-600"></div>
            </label>
          </div>

          <div className="flex items-center justify-between p-4 bg-slate-50 rounded-xl">
            <div>
              <p className="font-bold text-slate-800">O'z-Zarafshon</p>
              <p className="text-sm text-slate-500">Iloji bor dasturlar</p>
            </div>
            <label className="relative inline-flex items-center cursor-pointer">
              <input
                type="checkbox"
                checked={notifications.sms}
                onChange={(e) => setNotifications({...notifications, sms: e.target.checked})}
                className="sr-only peer"
              />
              <div className="w-11 h-6 bg-slate-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-emerald-300 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-emerald-600"></div>
            </label>
          </div>
        </div>
      </div>

      {/* Additional Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-2xl p-6 border border-blue-200 text-center">
          <Bell size={32} className="text-blue-600 mx-auto mb-3" />
          <h4 className="font-bold text-blue-900 mb-2">Bildirishnomalar</h4>
          <p className="text-sm text-blue-700">Buyurtma va xabarlar</p>
          <button className="mt-4 px-4 py-2 bg-blue-600 text-white rounded-lg text-sm font-bold hover:bg-blue-700 transition">
            FAOL
          </button>
        </div>

        <div className="bg-gradient-to-br from-rose-50 to-rose-100 rounded-2xl p-6 border border-rose-200 text-center">
          <MapPin size={32} className="text-rose-600 mx-auto mb-3" />
          <h4 className="font-bold text-rose-900 mb-2">Hudud</h4>
          <p className="text-sm text-rose-700">O'zbekiston</p>
          <button className="mt-4 px-4 py-2 bg-rose-600 text-white rounded-lg text-sm font-bold hover:bg-rose-700 transition">
            O'ZGARTRISH
          </button>
        </div>

        <div className="bg-gradient-to-br from-amber-50 to-amber-100 rounded-2xl p-6 border border-amber-200 text-center">
          <Shield size={32} className="text-amber-600 mx-auto mb-3" />
          <h4 className="font-bold text-amber-900 mb-2">Xavfsizlik</h4>
          <p className="text-sm text-amber-700">Ikki bosqichli autentifikatsiya</p>
          <button className="mt-4 px-4 py-2 bg-amber-600 text-white rounded-lg text-sm font-bold hover:bg-amber-700 transition">
            SOZLASH
          </button>
        </div>
      </div>
    </div>
  );
}

export default ProfileSettings;
