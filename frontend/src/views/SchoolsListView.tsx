import { Search, Filter, MoreHorizontal, School } from 'lucide-react';

interface SchoolsListViewProps {
  onViewDetail: (id: number) => void;
}

export default function SchoolsListView({ onViewDetail }: SchoolsListViewProps) {
  const schools = [
    { id: 1, name: 'Springfield High School', cct: '09DPR1234A', students: 1250, city: 'Springfield', status: 'Active' },
    { id: 2, name: 'Westside Academy', cct: '15DST5678B', students: 850, city: 'Westside', status: 'Active' },
    { id: 3, name: 'North Hills Charter', cct: '21EES9012C', students: 420, city: 'North Hills', status: 'Pending' },
    { id: 4, name: 'Eastside Elementary', cct: '09DPR3456D', students: 600, city: 'Eastside', status: 'Active' },
    { id: 5, name: 'Lincoln Middle School', cct: '11DST7890E', students: 900, city: 'Lincoln', status: 'Inactive' },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-gray-800">Schools Directory</h2>
        <div className="flex gap-3">
          <button className="px-4 py-2 border border-gray-200 rounded-lg hover:bg-gray-50 text-sm font-medium flex items-center gap-2">
            <Filter size={16} /> Filter
          </button>
          <button className="px-4 py-2 bg-[#1B5E63] text-white rounded-lg hover:bg-[#154a4e] transition-colors text-sm font-medium">
            + Add School
          </button>
        </div>
      </div>

      <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
        <div className="p-4 border-b border-gray-100 flex gap-4">
          <div className="relative flex-1 max-w-md">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input 
              type="text" 
              placeholder="Search schools..." 
              className="pl-10 pr-4 py-2 w-full border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-[#1B5E63]/20 focus:border-[#1B5E63]"
            />
          </div>
        </div>
        
        <table className="w-full text-left text-sm">
          <thead className="bg-gray-50 text-gray-500">
            <tr>
              <th className="px-6 py-4 font-medium">Nombre</th>
              <th className="px-6 py-4 font-medium">CCT</th>
              <th className="px-6 py-4 font-medium text-right">Acciones</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100">
            {schools.map((school) => (
              <tr key={school.id} className="hover:bg-gray-50/50">
                <td className="px-6 py-4 font-medium text-gray-900 flex items-center gap-3">
                  <div className="w-8 h-8 rounded-full bg-[#1B5E63]/10 flex items-center justify-center text-[#1B5E63]">
                    <School size={16} />
                  </div>
                  {school.name}
                </td>
                <td className="px-6 py-4 text-gray-600">{school.cct}</td>
                <td className="px-6 py-4 text-right">
                  <button 
                    onClick={() => onViewDetail(school.id)}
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
