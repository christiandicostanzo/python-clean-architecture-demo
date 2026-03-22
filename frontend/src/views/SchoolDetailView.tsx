import { ArrowLeft, Download, FileText } from 'lucide-react';

interface SchoolDetailViewProps {
  schoolId: number;
  onBack: () => void;
}

export default function SchoolDetailView({ schoolId, onBack }: SchoolDetailViewProps) {
  // Mock data - in a real app this would be fetched based on schoolId
  const schoolName = "Springfield High School";
  
  const stats = [
    { label: 'Total Facturado', value: '$45,250.00', color: 'text-gray-900' },
    { label: 'Total Pagado', value: '$32,150.00', color: 'text-green-600' },
    { label: 'Total Pendiente', value: '$13,100.00', color: 'text-red-600' },
  ];

  const invoices = [
    { id: 'INV-001', school: 'Springfield High', student: 'Ana Silva', description: 'Tuition Fee - March', date: 'Feb 15, 2024', status: 'Paid', amount: '$12,450.00' },
    { id: 'INV-003', school: 'Springfield High', student: 'Maria Garcia', description: 'Annual Enrollment', date: 'Feb 12, 2024', status: 'Overdue', amount: '$15,100.00' },
    { id: 'INV-005', school: 'Springfield High', student: 'Tom Jones', description: 'Lab Fee', date: 'Feb 18, 2024', status: 'Pending', amount: '$5,200.00' },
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
          <h2 className="text-2xl font-bold text-gray-800">{schoolName}</h2>
          <p className="text-sm text-gray-500">School Details & Financial Overview</p>
        </div>
      </div>

      {/* Section 1: Estado de cuenta */}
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

      {/* Section 2: Invoices Datagrid */}
      <section>
        <div className="flex justify-between items-center mb-4">
          <h3 className="text-lg font-semibold text-gray-800">Invoices</h3>
          <button className="px-4 py-2 border border-gray-200 rounded-lg hover:bg-gray-50 text-sm font-medium flex items-center gap-2">
            <Download size={16} /> Export
          </button>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden">
          <table className="w-full text-left text-sm">
            <thead className="bg-gray-50 text-gray-500">
              <tr>
                <th className="px-6 py-4 font-medium">Escuela</th>
                <th className="px-6 py-4 font-medium">Estudiante</th>
                <th className="px-6 py-4 font-medium">Descripcion</th>
                <th className="px-6 py-4 font-medium">Fecha Emisión</th>
                <th className="px-6 py-4 font-medium">Estado</th>
                <th className="px-6 py-4 font-medium">Total</th>
                <th className="px-6 py-4 font-medium text-right">Acciones</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {invoices.map((invoice) => (
                <tr key={invoice.id} className="hover:bg-gray-50/50">
                  <td className="px-6 py-4 font-medium text-gray-900">{invoice.school}</td>
                  <td className="px-6 py-4 text-gray-600">{invoice.student}</td>
                  <td className="px-6 py-4 text-gray-600">{invoice.description}</td>
                  <td className="px-6 py-4 text-gray-600">{invoice.date}</td>
                  <td className="px-6 py-4">
                    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                      invoice.status === 'Paid' ? 'bg-green-100 text-green-800' :
                      invoice.status === 'Pending' ? 'bg-blue-100 text-blue-800' :
                      'bg-red-100 text-red-800'
                    }`}>
                      {invoice.status}
                    </span>
                  </td>
                  <td className="px-6 py-4 font-medium text-gray-900">{invoice.amount}</td>
                  <td className="px-6 py-4 text-right">
                    <button className="px-3 py-1.5 text-sm text-[#1B5E63] hover:bg-[#1B5E63]/10 border border-[#1B5E63] rounded-lg transition-colors font-medium">
                      Ver detalle
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
