import { ArrowLeft } from 'lucide-react';

interface StudentDetailViewProps {
  studentId: number;
  onBack: () => void;
}

export default function StudentDetailView({ studentId, onBack }: StudentDetailViewProps) {
  // Mock data - in a real app this would be fetched based on studentId
  const student = {
    name: 'Ana Silva',
    curp: 'SILA050101MDFRRNA1',
    email: 'ana.silva@example.com',
    school: 'Springfield High School'
  };
  
  const stats = [
    { label: 'Total Facturado', value: '$12,450.00', color: 'text-gray-900' },
    { label: 'Total Pagado', value: '$8,250.00', color: 'text-green-600' },
    { label: 'Total Pendiente', value: '$4,200.00', color: 'text-red-600' },
  ];

  return (
    <div className="space-y-8">
      {/* Header with Back Button */}
      <div className="flex items-center gap-4">
        <button 
          onClick={onBack}
          className="p-2 hover:bg-gray-100 rounded-lg text-gray-600 transition-colors"
        >
          <ArrowLeft size={20} />
        </button>
        <div>
          <h2 className="text-2xl font-bold text-gray-800">Student Details</h2>
          <p className="text-sm text-gray-500">Personal Information & Financial Overview</p>
        </div>
      </div>

      {/* Section 1: Student Information */}
      <section className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <h3 className="text-lg font-semibold text-gray-800 mb-6 border-b border-gray-100 pb-2">Personal Information</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <p className="text-sm font-bold text-gray-900">Nombre</p>
            <p className="text-gray-600 mt-1">{student.name}</p>
          </div>
          <div>
            <p className="text-sm font-bold text-gray-900">CURP</p>
            <p className="text-gray-600 mt-1 font-mono">{student.curp}</p>
          </div>
          <div>
            <p className="text-sm font-bold text-gray-900">Email</p>
            <p className="text-gray-600 mt-1">{student.email}</p>
          </div>
          <div>
            <p className="text-sm font-bold text-gray-900">Colegio</p>
            <p className="text-gray-600 mt-1">{student.school}</p>
          </div>
        </div>
      </section>

      {/* Section 2: Estado de cuenta */}
      <section>
        <h3 className="text-lg font-semibold text-gray-800 mb-4">Estado de cuenta</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {stats.map((stat, index) => (
            <div key={index} className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
              <p className="text-sm text-gray-500 mb-1">{stat.label}</p>
              <h3 className={`text-2xl font-bold ${stat.color}`}>{stat.value}</h3>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
