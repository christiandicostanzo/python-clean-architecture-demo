import { Download, FileText, Filter } from 'lucide-react';

export default function InvoicesView() {
  const invoices = [
    { id: 'INV-001', school: 'Springfield High', student: 'Ana Silva', description: 'Tuition Fee - March', date: 'Feb 15, 2024', status: 'Paid', amount: '$12,450.00' },
    { id: 'INV-002', school: 'Westside Academy', student: 'John Doe', description: 'Lab Fee', date: 'Feb 14, 2024', status: 'Pending', amount: '$8,320.50' },
    { id: 'INV-003', school: 'North Hills', student: 'James Wilson', description: 'Annual Enrollment', date: 'Feb 12, 2024', status: 'Overdue', amount: '$15,100.00' },
    { id: 'INV-004', school: 'Eastside Elem', student: 'Emily Davis', description: 'Books and Supplies', date: 'Feb 10, 2024', status: 'Paid', amount: '$4,500.00' },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-gray-800">Invoices</h2>
        <div className="flex gap-3">
          <button className="px-4 py-2 border border-gray-200 rounded-lg hover:bg-gray-50 text-sm font-medium flex items-center gap-2">
            <Download size={16} /> Export
          </button>
          <button className="px-4 py-2 bg-[#1B5E63] text-white rounded-lg hover:bg-[#154a4e] transition-colors text-sm font-medium">
            + Create Invoice
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <p className="text-sm text-gray-500 mb-1">Total Outstanding</p>
          <h3 className="text-2xl font-bold text-gray-900">$23,420.50</h3>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <p className="text-sm text-gray-500 mb-1">Paid this Month</p>
          <h3 className="text-2xl font-bold text-gray-900">$45,120.00</h3>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <p className="text-sm text-gray-500 mb-1">Overdue</p>
          <h3 className="text-2xl font-bold text-red-600">$15,100.00</h3>
        </div>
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
    </div>
  );
}
