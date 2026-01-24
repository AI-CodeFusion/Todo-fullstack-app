// components/task/task-item.tsx
import React from 'react';
import { Task } from '@/hooks/use-tasks';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';

interface TaskItemProps {
  task: Task;
  onToggleCompletion: (id: string) => void;
  onDelete: (id: string) => void;
}

export const TaskItem: React.FC<TaskItemProps> = ({ 
  task, 
  onToggleCompletion, 
  onDelete 
}) => {
  const handleToggleCompletion = () => {
    onToggleCompletion(task.id);
  };

  const handleDelete = () => {
    onDelete(task.id);
  };

  return (
    <Card className={`transition-all ${task.isCompleted ? 'bg-green-50 opacity-75' : ''}`}>
      <CardContent className="p-4 flex items-start justify-between">
        <div className="flex items-start space-x-3">
          <input
            type="checkbox"
            checked={task.isCompleted}
            onChange={handleToggleCompletion}
            className="mt-1 h-5 w-5 rounded border-gray-300 text-blue-600 focus:ring-blue-500"
          />
          <div>
            <h3 className={`font-medium ${task.isCompleted ? 'line-through text-gray-500' : 'text-gray-900'}`}>
              {task.title}
            </h3>
            {task.description && (
              <p className={`mt-1 text-sm ${task.isCompleted ? 'line-through text-gray-500' : 'text-gray-600'}`}>
                {task.description}
              </p>
            )}
            {task.dueDate && (
              <p className="mt-1 text-xs text-gray-500">
                Due: {new Date(task.dueDate).toLocaleDateString()}
              </p>
            )}
          </div>
        </div>
        <div className="flex space-x-2">
          <Button 
            variant="outline" 
            size="sm"
            onClick={handleDelete}
            className="text-red-600 hover:text-red-800"
          >
            Delete
          </Button>
        </div>
      </CardContent>
    </Card>
  );
};