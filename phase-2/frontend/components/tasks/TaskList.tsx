'use client';

import { useState, useEffect } from 'react';
import { api, handleAPIError } from '@/lib/api';
import type { Task, CreateTaskRequest, UpdateTaskRequest } from '@/lib/types';
import { TaskCard } from './TaskCard';
import { TaskForm } from './TaskForm';
import { TaskSummary } from './TaskSummary';
import { Spinner } from '@/components/ui/Spinner';

interface TaskListProps {
  userId: string;
}

export function TaskList({ userId }: TaskListProps) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [editingTask, setEditingTask] = useState<Task | null>(null);

  useEffect(() => {
    fetchTasks();
  }, [userId]);

  async function fetchTasks() {
    try {
      setLoading(true);
      setError(null);
      const response = await api.tasks.list(userId);
      setTasks(response.tasks);
    } catch (err) {
      const message = await handleAPIError(err);
      setError(message);
    } finally {
      setLoading(false);
    }
  }

  async function handleCreateTask(data: CreateTaskRequest) {
    const newTask = await api.tasks.create(userId, data);
    setTasks([newTask, ...tasks]);
  }

  async function handleUpdateTask(data: UpdateTaskRequest) {
    if (!editingTask) return;

    const updatedTask = await api.tasks.update(userId, editingTask.id, data);
    setTasks(tasks.map(t => t.id === updatedTask.id ? updatedTask : t));
    setEditingTask(null);
  }

  async function handleToggleComplete(taskId: number) {
    // Optimistic update
    setTasks(tasks.map(t =>
      t.id === taskId ? { ...t, completed: !t.completed } : t
    ));

    try {
      const updatedTask = await api.tasks.toggleComplete(userId, taskId);
      setTasks(tasks.map(t => t.id === updatedTask.id ? updatedTask : t));
    } catch (err) {
      // Rollback on error
      setTasks(tasks.map(t =>
        t.id === taskId ? { ...t, completed: !t.completed } : t
      ));
      const message = await handleAPIError(err);
      alert(message);
    }
  }

  async function handleDeleteTask(taskId: number) {
    try {
      await api.tasks.delete(userId, taskId);
      setTasks(tasks.filter(t => t.id !== taskId));
    } catch (err) {
      const message = await handleAPIError(err);
      alert(message);
    }
  }

  if (loading) return <Spinner />;

  if (error) {
    return (
      <div className="rounded-md bg-red-50 p-4">
        <p className="text-sm text-red-800">{error}</p>
      </div>
    );
  }

  const summary = {
    total: tasks.length,
    completed: tasks.filter(t => t.completed).length,
    pending: tasks.filter(t => !t.completed).length,
  };

  return (
    <div className="space-y-6">
      <TaskSummary summary={summary} />

      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">
          {editingTask ? 'Edit Task' : 'Add New Task'}
        </h2>
        <TaskForm
          task={editingTask || undefined}
          onSubmit={editingTask ? handleUpdateTask : handleCreateTask}
          onCancel={() => setEditingTask(null)}
        />
      </div>

      <div>
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Your Tasks</h2>
        {tasks.length === 0 ? (
          <div className="bg-white rounded-lg shadow p-8 text-center">
            <p className="text-gray-500">No tasks yet. Create your first task above!</p>
          </div>
        ) : (
          <div className="space-y-3">
            {tasks.map(task => (
              <TaskCard
                key={task.id}
                task={task}
                onToggleComplete={handleToggleComplete}
                onEdit={setEditingTask}
                onDelete={handleDeleteTask}
              />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
