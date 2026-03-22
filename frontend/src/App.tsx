import { useState } from 'react';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import SchoolsView from './views/SchoolsView';
import SchoolsListView from './views/SchoolsListView';
import SchoolDetailView from './views/SchoolDetailView';
import StudentsView from './views/StudentsView';
import StudentDetailView from './views/StudentDetailView';
import InvoicesView from './views/InvoicesView';

export default function App() {
  const [activeTab, setActiveTab] = useState('schools');
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const [selectedSchoolId, setSelectedSchoolId] = useState<number | null>(null);
  const [selectedStudentId, setSelectedStudentId] = useState<number | null>(null);

  const handleTabChange = (tab: string) => {
    setActiveTab(tab);
    setSelectedSchoolId(null); // Reset detail view when changing tabs
    setSelectedStudentId(null);
  };

  const renderContent = () => {
    switch (activeTab) {
      case 'dashboard':
        return <SchoolsView />;
      case 'schools':
        if (selectedSchoolId) {
          return <SchoolDetailView schoolId={selectedSchoolId} onBack={() => setSelectedSchoolId(null)} />;
        }
        return <SchoolsListView onViewDetail={setSelectedSchoolId} />;
      case 'students':
        if (selectedStudentId) {
          return <StudentDetailView studentId={selectedStudentId} onBack={() => setSelectedStudentId(null)} />;
        }
        return <StudentsView onViewDetail={setSelectedStudentId} />;
      case 'invoices':
        return <InvoicesView />;
      default:
        return <SchoolsView />;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex font-sans">
      <Sidebar 
        activeTab={activeTab} 
        setActiveTab={handleTabChange} 
        isOpen={isSidebarOpen}
        setIsOpen={setIsSidebarOpen}
      />
      
      <div className="flex-1 flex flex-col min-w-0">
        <Header 
          onMenuClick={() => setIsSidebarOpen(true)} 
          title={activeTab === 'dashboard' ? 'Dashboard Overview' : activeTab}
        />
        
        <main className="flex-1 p-4 lg:p-8 overflow-y-auto">
          <div className="max-w-7xl mx-auto">
            {renderContent()}
          </div>
        </main>
      </div>
    </div>
  );
}
