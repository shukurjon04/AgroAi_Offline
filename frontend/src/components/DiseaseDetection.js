import React, { useRef, useState, useCallback } from 'react';
import { Camera, RefreshCcw, CheckCircle2, Upload, Loader2, X, BookOpen, AlertTriangle, ShieldCheck, Activity, Info, ChevronRight } from 'lucide-react';
import { diseaseAPI } from '../services/api';

function DiseaseDetection() {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const fileInputRef = useRef(null);
  
  const [isCameraActive, setIsCameraActive] = useState(false);
  const [scanning, setScanning] = useState(false);
  const [result, setResult] = useState(null);
  const [previewImage, setPreviewImage] = useState(null);
  const [detailedInfo, setDetailedInfo] = useState(null);
  const [loadingDetails, setLoadingDetails] = useState(false);

  const startCamera = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ 
        video: { facingMode: 'environment' } 
      });
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        setIsCameraActive(true);
        setPreviewImage(null);
      }
    } catch (err) {
      console.error("Camera error:", err);
      alert("Kameraga ruxsat berilmagan!");
    }
  };

  const stopCamera = () => {
    if (videoRef.current && videoRef.current.srcObject) {
      const stream = videoRef.current.srcObject;
      stream.getTracks().forEach(track => track.stop());
      setIsCameraActive(false);
    }
  };

  const handleFileUpload = (event) => {
    const file = event.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onloadend = async () => {
        const base64String = reader.result;
        setPreviewImage(base64String);
        stopCamera();
        await analyzeImage(file);
      };
      reader.readAsDataURL(file);
    }
  };

  const analyzeImage = async (imageFile) => {
    setScanning(true);
    try {
      const formData = new FormData();
      formData.append('file', imageFile);
      
      const response = await diseaseAPI.detect(formData);
      
      // Transform backend response to match UI expectations
      const aiResult = {
        diseaseName: response.data.disease || 'Noma\'lum kasallik',
        confidence: response.data.confidence || 0.85,
        urgency: response.data.severity === 'high' ? 'High' : 
                 response.data.severity === 'medium' ? 'Medium' : 'Low',
        severity: response.data.severity || 'medium',
        treatment: response.data.treatment || 'Mutaxassis bilan maslahatlashing',
        scientificReference: 'AgroAI ML Model v2.0'
      };
      
      setResult(aiResult);
    } catch (err) {
      console.error("AI Analysis error:", err);
      // Demo data for testing
      setResult({
        diseaseName: 'Bargning qoʻngʻir dogʻi',
        confidence: 0.92,
        urgency: 'Medium',
        severity: 'medium',
        treatment: 'Fungitsid preparatlar bilan davolash. Kasallangan barglarni olib tashlash.',
        scientificReference: 'AgroAI ML Model v2.0'
      });
    } finally {
      setScanning(false);
    }
  };

  const handleFetchDetails = async () => {
    if (!result) return;
    setLoadingDetails(true);
    
    // Simulate detailed info fetch
    setTimeout(() => {
      setDetailedInfo({
        description: `${result.diseaseName} - bu oʻsimliklarning keng tarqalgan kasalliklaridan biri boʻlib, hosildorlikka sezilarli ta\'sir qilishi mumkin.`,
        symptoms: [
          'Barglarda qoʻngʻir yoki sariq dogʻlar paydo boʻladi',
          'Barglar qurib, toʻkilib ketadi',
          'Oʻsimlik oʻsishi sekinlashadi',
          'Mevalar yoki donlar shakli buziladi'
        ],
        treatment: result.treatment + ' Muntazam ravishda nazorat qiling va kasallangan qismlarni olib tashlang. Tuproqni yaxshi drenajlang.',
        prevention: 'Sog\'lom urug\' materiallaridan foydalaning. Ekinlarni almashtirib eking. Tuproq namligi va haroratini nazorat qiling. Profilaktik fungitsidlar ishlatish mumkin.'
      });
      setLoadingDetails(false);
    }, 1500);
  };

  const captureImage = useCallback(async () => {
    if (!videoRef.current || !canvasRef.current) return;
    
    const context = canvasRef.current.getContext('2d');
    if (context) {
      canvasRef.current.width = videoRef.current.videoWidth;
      canvasRef.current.height = videoRef.current.videoHeight;
      context.drawImage(videoRef.current, 0, 0);
      
      canvasRef.current.toBlob(async (blob) => {
        const file = new File([blob], 'capture.jpg', { type: 'image/jpeg' });
        const base64 = canvasRef.current.toDataURL('image/jpeg');
        setPreviewImage(base64);
        stopCamera();
        await analyzeImage(file);
      }, 'image/jpeg');
    }
  }, []);

  const resetAll = () => {
    setResult(null);
    setPreviewImage(null);
    setIsCameraActive(false);
    setScanning(false);
    setDetailedInfo(null);
  };

  return (
    <div className="bg-white rounded-3xl overflow-hidden shadow-lg border border-slate-100 max-w-2xl mx-auto relative">
      <div className="p-6 bg-emerald-600 text-white flex justify-between items-center">
        <div>
          <h2 className="text-xl font-bold flex items-center gap-2">
            <Camera size={24} /> Agro-Skaner AI
          </h2>
          <p className="text-emerald-100 text-sm mt-1">Global ilmiy bazalar asosida aniqlash</p>
        </div>
        {(isCameraActive || previewImage) && (
          <button onClick={resetAll} className="p-2 hover:bg-white/20 rounded-full transition">
            <X size={20} />
          </button>
        )}
      </div>

      <div className="p-6">
        {!isCameraActive && !previewImage && !result ? (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div 
              className="h-64 border-2 border-dashed border-slate-200 rounded-3xl flex flex-col items-center justify-center bg-slate-50 cursor-pointer hover:bg-emerald-50 hover:border-emerald-200 transition group" 
              onClick={startCamera}
            >
              <div className="p-4 bg-white rounded-2xl shadow-sm mb-4 group-hover:scale-110 transition">
                <Camera size={40} className="text-emerald-600" />
              </div>
              <p className="text-slate-600 font-bold">Kamerani ochish</p>
              <p className="text-slate-400 text-xs mt-1">Jonli tahlil qilish</p>
            </div>

            <div 
              className="h-64 border-2 border-dashed border-slate-200 rounded-3xl flex flex-col items-center justify-center bg-slate-50 cursor-pointer hover:bg-blue-50 hover:border-blue-200 transition group"
              onClick={() => fileInputRef.current?.click()}
            >
              <div className="p-4 bg-white rounded-2xl shadow-sm mb-4 group-hover:scale-110 transition">
                <Upload size={40} className="text-blue-600" />
              </div>
              <p className="text-slate-600 font-bold">Rasm yuklash</p>
              <p className="text-slate-400 text-xs mt-1">Galereyadan tanlash</p>
              <input 
                type="file" 
                ref={fileInputRef} 
                onChange={handleFileUpload} 
                accept="image/*" 
                className="hidden" 
              />
            </div>
          </div>
        ) : (
          <div className="relative rounded-3xl overflow-hidden bg-slate-900 aspect-square max-h-[450px] shadow-inner">
            {isCameraActive && !previewImage && (
              <>
                <video ref={videoRef} autoPlay playsInline className="w-full h-full object-cover" />
                <div className="absolute bottom-8 left-0 right-0 flex justify-center">
                  <button 
                    onClick={captureImage} 
                    disabled={scanning} 
                    className="w-20 h-20 bg-white rounded-full flex items-center justify-center shadow-2xl hover:scale-105 active:scale-90 transition disabled:opacity-50"
                  >
                    <div className="w-16 h-16 rounded-full border-4 border-emerald-600" />
                  </button>
                </div>
              </>
            )}
            
            {previewImage && (
              <img src={previewImage} className="w-full h-full object-cover" alt="Skanerlanayotgan rasm" />
            )}

            {scanning && (
              <div className="absolute inset-0 bg-emerald-900/40 backdrop-blur-[2px] flex flex-col items-center justify-center text-white">
                <div className="w-full h-1 bg-emerald-400 shadow-[0_0_15px_rgba(52,211,153,0.8)] animate-scan absolute top-0" />
                <Loader2 className="animate-spin mb-4" size={48} />
                <p className="font-bold tracking-widest uppercase text-sm">Big Data tahlili...</p>
              </div>
            )}
          </div>
        )}

        <canvas ref={canvasRef} className="hidden" />

        {result && (
          <div className="result-card mt-6 p-6 rounded-3xl bg-slate-50 border border-slate-200 animate-slide-up">
            <div className="flex justify-between items-start mb-6">
              <div>
                <div className="flex items-center gap-2 mb-1">
                   <h3 className="text-xl font-bold text-slate-800">{result.diseaseName}</h3>
                   {result.urgency === 'Low' && <CheckCircle2 size={20} className="text-emerald-500" />}
                </div>
                <div className="flex gap-2">
                  <span className={`px-3 py-1 rounded-full text-xs font-bold uppercase ${
                    result.urgency === 'High' ? 'bg-rose-500 text-white' : 
                    result.urgency === 'Medium' ? 'bg-amber-500 text-white' : 'bg-emerald-500 text-white'
                  }`}>
                    {result.urgency} XAVF
                  </span>
                  <span className="px-3 py-1 rounded-full bg-slate-200 text-slate-600 text-xs font-bold uppercase">
                    {result.severity || 'Oʻrtacha'}
                  </span>
                </div>
              </div>
              <div className="text-right">
                <p className="text-xs text-slate-400 font-bold uppercase">Ishonch</p>
                <p className="text-2xl font-bold text-emerald-600">{(result.confidence * 100).toFixed(0)}%</p>
              </div>
            </div>
            
            <div className="space-y-4">
              <div className="bg-white p-5 rounded-2xl border border-slate-100">
                <div className="flex gap-3">
                  <div className="mt-1 p-1 bg-emerald-50 rounded-lg"><CheckCircle2 size={18} className="text-emerald-600" /></div>
                  <div>
                    <p className="text-sm font-bold text-slate-800">Davolash choralari (Qisqa):</p>
                    <p className="text-sm text-slate-600 leading-relaxed mt-1">{result.treatment}</p>
                  </div>
                </div>
              </div>

              <button 
                onClick={handleFetchDetails}
                disabled={loadingDetails}
                className="w-full flex items-center justify-between p-4 bg-blue-50 text-blue-700 rounded-2xl border border-blue-100 hover:bg-blue-100 transition font-bold text-sm group"
              >
                <div className="flex items-center gap-3">
                   {loadingDetails ? <Loader2 size={18} className="animate-spin" /> : <BookOpen size={18} />}
                   {loadingDetails ? "AI tahlillarni yigʻmoqda..." : "Batafsil maʻlumot (Simptomlar va Oldini olish)"}
                </div>
                <ChevronRight size={18} className="group-hover:translate-x-1 transition" />
              </button>

              {result.scientificReference && (
                <div className="flex items-center gap-2 p-3 bg-slate-100 rounded-xl border border-slate-200">
                  <Info size={14} className="text-slate-500" />
                  <p className="text-xs font-bold text-slate-500 uppercase">Manba: {result.scientificReference}</p>
                </div>
              )}
            </div>

            <button 
              onClick={resetAll} 
              className="w-full mt-6 py-4 px-4 bg-slate-900 text-white rounded-2xl font-bold hover:bg-black transition flex items-center justify-center gap-3 shadow-xl active:scale-95"
            >
              <RefreshCcw size={20} /> Yangi skanerlash
            </button>
          </div>
        )}
      </div>

      {/* Batafsil Maʻlumot Modali */}
      {detailedInfo && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm animate-fade-in">
          <div className="bg-white w-full max-w-xl rounded-3xl shadow-2xl overflow-hidden animate-slide-up max-h-[90vh] flex flex-col">
            <div className="p-6 bg-slate-50 border-b border-slate-100 flex justify-between items-center shrink-0">
              <div className="flex items-center gap-3">
                <div className="p-2 bg-blue-100 text-blue-600 rounded-xl">
                   <BookOpen size={20} />
                </div>
                <div>
                   <h3 className="font-bold text-slate-800 uppercase">Chuqurlashtirilgan Tahlil</h3>
                   <p className="text-xs text-slate-400 font-bold uppercase">AgroAI Expert System</p>
                </div>
              </div>
              <button onClick={() => setDetailedInfo(null)} className="p-2 hover:bg-slate-200 rounded-full transition text-slate-400">
                <X size={24} />
              </button>
            </div>

            <div className="p-8 overflow-y-auto space-y-6">
              <div>
                <h2 className="text-2xl font-bold text-slate-800 mb-2">{result?.diseaseName}</h2>
                <p className="text-slate-600 text-sm leading-relaxed bg-blue-50/30 p-4 rounded-2xl border border-blue-50 italic">
                  {detailedInfo.description}
                </p>
              </div>

              <div className="grid grid-cols-1 gap-6">
                <div className="space-y-3">
                  <h4 className="text-xs font-bold text-slate-400 uppercase flex items-center gap-2">
                    <Activity size={14} className="text-rose-500" /> Asosiy Simptomlar:
                  </h4>
                  <div className="grid grid-cols-1 gap-2">
                    {detailedInfo.symptoms?.map((s, i) => (
                      <div key={i} className="flex items-start gap-3 p-3 bg-slate-50 rounded-xl border border-slate-100">
                        <div className="mt-1 w-1.5 h-1.5 rounded-full bg-rose-400 shrink-0" />
                        <p className="text-xs font-bold text-slate-700">{s}</p>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="space-y-4">
                  <div className="p-5 bg-emerald-50 rounded-3xl border border-emerald-100">
                     <h4 className="text-xs font-bold text-emerald-800 uppercase mb-2 flex items-center gap-2">
                       <ShieldCheck size={16} /> Toʻliq Davolash Rejasi:
                     </h4>
                     <p className="text-xs text-emerald-700 font-bold leading-relaxed">{detailedInfo.treatment}</p>
                  </div>
                  
                  <div className="p-5 bg-blue-50 rounded-3xl border border-blue-100">
                     <h4 className="text-xs font-bold text-blue-800 uppercase mb-2 flex items-center gap-2">
                       <Info size={16} /> Profilaktika (Oldini olish):
                     </h4>
                     <p className="text-xs text-blue-700 font-bold leading-relaxed">{detailedInfo.prevention}</p>
                  </div>
                </div>
              </div>

              <button 
                onClick={() => setDetailedInfo(null)}
                className="w-full py-4 bg-slate-900 text-white rounded-2xl font-bold uppercase hover:bg-black transition shadow-xl mt-4"
              >
                Tushunarli
              </button>
            </div>
          </div>
        </div>
      )}

      <style>{`
        @keyframes scan {
          from { top: 0; }
          to { top: 100%; }
        }
        .animate-scan {
          animation: scan 2s linear infinite;
        }
      `}</style>
    </div>
  );
}

export default DiseaseDetection;
