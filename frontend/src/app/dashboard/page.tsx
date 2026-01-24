// app/dashboard/page.tsx
'use client';

import React, { useState, useEffect } from 'react';
import { useAuth } from '@/hooks/use-auth';
import { useTasks } from '@/hooks/use-tasks';
import { useRouter } from 'next/navigation';
import ProtectedRoute from '@/components/auth/protected-route';
import TaskList from '@/components/task/task-list';
import TaskForm from '@/components/task/task-form';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

const DashboardPage = () => {
  const { user, logout } = useAuth();
  const {
    tasks,
    loading,
    error,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion
  } = useTasks();
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<any>(null);
  const router = useRouter();

  // Fetch tasks when component mounts
  useEffect(() => {
    fetchTasks();
  }, [fetchTasks]);

  const handleCreateTask = async (taskData: any) => {
    const newTask = await createTask(taskData);
    if (newTask) {
      setShowForm(false);
    }
  };

  const handleUpdateTask = async () => {
    if (editingTask) {
      const updatedTask = await updateTask(editingTask.id, editingTask);
      if (updatedTask) {
        setEditingTask(null);
      }
    }
  };

  const handleEditTask = (task: any) => {
    setEditingTask(task);
    setShowForm(true);
  };

  const handleCancelEdit = () => {
    setEditingTask(null);
    setShowForm(false);
  };

  const handleLogout = async () => {
    await logout();
    router.push('/(auth)');
  };

  return (
    <ProtectedRoute>
      <div className="container mx-auto py-4 sm:py-8 px-4">
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-6 sm:mb-8 gap-4">
          <h1 className="text-2xl sm:text-3xl font-bold">Task Dashboard</h1>
          <div className="flex items-center space-x-3 w-full sm:w-auto">
            <span className="text-sm sm:text-base break-all">Welcome, {user?.name || user?.email}</span>
            <Button
              variant="outline"
              onClick={handleLogout}
              className="w-full sm:w-auto"
            >
              Logout
            </Button>
          </div>
        </div>

        <div className="grid grid-cols-1 gap-6 sm:gap-8">
          <div>
            <TaskList
              tasks={tasks}
              loading={loading}
              error={error}
              onToggleCompletion={toggleTaskCompletion}
              onDelete={deleteTask}
            />
          </div>

          <div>
            <Card>
              <CardHeader>
                <CardTitle className="text-lg sm:text-xl">
                  {showForm
                    ? (editingTask ? 'Edit Task' : 'Create New Task')
                    : 'Manage Tasks'}
                </CardTitle>
              </CardHeader>
              <CardContent>
                {!showForm ? (
                  <div className="space-y-4">
                    <Button
                      className="w-full py-5 text-base"
                      onClick={() => setShowForm(true)}
                    >
                      Create New Task
                    </Button>
                    <p className="text-sm text-gray-600">
                      Click the button above to create a new task or manage your existing tasks.
                    </p>
                  </div>
                ) : (
                  <TaskForm
                    onSubmit={editingTask ? handleUpdateTask : handleCreateTask}
                    onCancel={handleCancelEdit}
                    initialData={editingTask}
                    isEditing={!!editingTask}
                  />
                )}
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
};

export default DashboardPage;