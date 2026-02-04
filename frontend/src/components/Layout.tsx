import { Suspense } from 'react';
import { Outlet } from 'react-router-dom';
import { Sidebar } from './Sidebar';

export function Layout() {
  return (
    <div className="flex min-h-screen bg-gray-50">
      <Sidebar />
      <main className="flex-1 p-8">
        <Suspense fallback={<div className="flex justify-center items-center h-full text-gray-500">Loading...</div>}>
          <Outlet />
        </Suspense>
      </main>
    </div>
  );
}
