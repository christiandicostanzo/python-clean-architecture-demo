import { Search, Filter, MoreHorizontal } from 'lucide-react';

interface StudentsViewProps {
  onViewDetail: (id: number) => void;
}

export default function StudentsView({ onViewDetail }: StudentsViewProps) {
  const students = [
    { id: 1, name: 'Ana Silva', curp: 'SILA050101MDFRRNA1', email: 'ana.silva@example.com', school: 'Springfield High', status: 'Active' },
    { id: 2, name: 'John Doe', curp: 'DOEJ040202HDFRRNA2', email: 'john.doe@example.com', school: 'Westside Academy', status: 'Active' },
    { id: 3, name: 'Maria Garcia', curp: 'GARM060303MDFRRNA3', email: 'maria.garcia@example.com', school: 'Springfield High', status: 'Pending' },
    { id: 4, name: 'James Wilson', curp: 'WILJ030404HDFRRNA4', email: 'james.wilson@example.com', school: 'North Hills', status: 'Inactive' },
    { id: 5, name: 'Sarah Brown', curp: 'BROS050505MDFRRNA5', email: 'sarah.brown@example.com', school: 'Westside Academy', status: 'Active' },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-gray-800">Students Directory</h2>
        <div className="flex gap-3">
          <button className="px-4 py-2 border border-gray-200 rounded-lg hover:bg-gray-50 text-sm font-medium flex items-center gap-2">
            <Filter size={16} /> Filter
          </button>
          <button className="px-4 py-2 bg-[#1B5E63] text-white rounded-lg hover:bg-[#154a4e] transition-colors text-sm font-medium">
            + Add Student
          </button>
        </div>
      </div>

      <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
        <div className="p-4 border-b border-gray-100 flex gap-4">
          <div className="relative flex-1 max-w-md">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input 
              type="text" 
              placeholder="Search students..." 
              className="pl-10 pr-4 py-2 w-full border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-[#1B5E63]/20 focus:border-[#1B5E63]"
            />
          </div>
        </div>
        
        <table className="w-full text-left text-sm">
          <thead className="bg-gray-50 text-gray-500">
            <tr>
              <th className="px-6 py-4 font-medium">Nombre</th>
              <th className="px-6 py-4 font-medium">CURP</th>
              <th className="px-6 py-4 font-medium">Email</th>
              <th className="px-6 py-4 font-medium">Colegio</th>
              <th className="px-6 py-4 font-medium text-right">Acciones</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100">
            {students.map((student) => (
              <tr key={student.id} className="hover:bg-gray-50/50">
                <td className="px-6 py-4 font-medium text-gray-900">{student.name}</td>
                <td className="px-6 py-4 text-gray-600 font-mono text-xs">{student.curp}</td>
                <td className="px-6 py-4 text-gray-600">{student.email}</td>
                <td className="px-6 py-4 text-gray-600">{student.school}</td>
                <td className="px-6 py-4 text-right">
                  <button 
                    onClick={() => onViewDetail(student.id)}
                    className="px-3 py-1.5 text-sm text-[#1B5E63] hover:bg-[#1B5E63]/10 border border-[#1B5E63] rounded-lg transition-colors font-medium"
                  >
                    Ver detalle
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
