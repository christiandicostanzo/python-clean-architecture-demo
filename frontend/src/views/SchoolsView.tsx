import { School, Users, CheckCircle, TrendingUp } from 'lucide-react';
import StatCard from '../components/StatCard';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const data = [
  { name: 'Jan', schools: 4 },
  { name: 'Feb', schools: 7 },
  { name: 'Mar', schools: 5 },
  { name: 'Apr', schools: 12 },
  { name: 'May', schools: 15 },
  { name: 'Jun', schools: 10 },
];

export default function SchoolsView() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-gray-800">Schools Overview</h2>
        <button className="px-4 py-2 bg-[#1B5E63] text-white rounded-lg hover:bg-[#154a4e] transition-colors text-sm font-medium">
          + Add School
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <StatCard 
          title="Total Schools" 
          value="124" 
          trend="+12%" 
          trendUp={true}
          icon={<School size={24} />}
          color="bg-[#1B5E63]"
        />
        <StatCard 
          title="Active Students" 
          value="45,231" 
          trend="+5.2%" 
          trendUp={true}
          icon={<Users size={24} />}
          color="bg-orange-500"
        />
        <StatCard 
          title="Collections Rate" 
          value="94.8%" 
          trend="-1.1%" 
          trendUp={false}
          icon={<CheckCircle size={24} />}
          color="bg-emerald-500"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">New Schools Onboarded</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="name" axisLine={false} tickLine={false} />
                <YAxis axisLine={false} tickLine={false} />
                <Tooltip />
                <Bar dataKey="schools" fill="#1B5E63" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Recent Activity</h3>
          <div className="space-y-4">
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className="flex items-center gap-4 p-3 hover:bg-gray-50 rounded-lg transition-colors">
                <div className="w-10 h-10 rounded-full bg-blue-50 flex items-center justify-center text-blue-600 font-bold">
                  S{i}
                </div>
                <div className="flex-1">
                  <p className="text-sm font-medium text-gray-900">Springfield High School</p>
                  <p className="text-xs text-gray-500">Updated enrollment data</p>
                </div>
                <span className="text-xs text-gray-400">2h ago</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
