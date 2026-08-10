'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { get } from '@/lib/api';

interface OnboardingStatus {
  is_llm_configured: boolean;
  is_video_profile_configured: boolean;
  is_first_prompt_generated: boolean;
  next_step: string;
}

export default function DashboardPage() {
  const router = useRouter();
  const [status, setStatus] = useState<OnboardingStatus | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function checkOnboarding() {
      try {
        const data = await get<OnboardingStatus>('/api/onboarding/status');
        setStatus(data);
        
        // Авто-редирект в onboarding если нужно
        if (!data.is_llm_configured) {
          router.push('/onboarding');
        }
      } catch (err) {
        console.error('Ошибка проверки onboarding:', err);
      } finally {
        setLoading(false);
      }
    }
    checkOnboarding();
  }, [router]);

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <p className="text-lg">Загрузка...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background p-8">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">Dashboard</h1>
        
        {/* Статус onboarding */}
        {status && (
          <div className="mb-8 p-4 rounded-lg border border-gray-800 bg-gray-900">
            <h2 className="text-xl font-semibold mb-4">Статус настройки</h2>
            <div className="space-y-2">
              <p className={status.is_llm_configured ? 'text-green-500' : 'text-red-500'}>
                {status.is_llm_configured ? '✓ AI модели настроены' : '✗ AI модели не настроены'}
              </p>
              <p className={status.is_video_profile_configured ? 'text-green-500' : 'text-yellow-500'}>
                {status.is_video_profile_configured ? '✓ Видео профили настроены' : '⚠ Видео профили не настроены'}
              </p>
              <p className={status.is_first_prompt_generated ? 'text-green-500' : 'text-gray-400'}>
                {status.is_first_prompt_generated ? '✓ Первый промт сгенерирован' : 'Первый промт еще не сгенерирован'}
              </p>
            </div>
            <p className="mt-4 text-gray-400">Следующий шаг: {status.next_step}</p>
          </div>
        )}

        {/* Навигация */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <Link href="/generate" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Генерация промта</h3>
            <p className="text-gray-400">Создать новый промт для AI-видео</p>
          </Link>

          <Link href="/video-items" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Видео элементы</h3>
            <p className="text-gray-400">Просмотр сгенерированных материалов</p>
          </Link>

          <Link href="/analytics" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Аналитика</h3>
            <p className="text-gray-400">Импорт CSV и статистика</p>
          </Link>

          <Link href="/insights" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Инсайты</h3>
            <p className="text-gray-400">Рекомендации на основе данных</p>
          </Link>

          <Link href="/templates" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Промт шаблоны</h3>
            <p className="text-gray-400">Управление шаблонами промтов</p>
          </Link>

          <Link href="/models" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">AI Модели</h3>
            <p className="text-gray-400">Провайдеры и назначение задач</p>
          </Link>

          <Link href="/publications" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Публикации</h3>
            <p className="text-gray-400">Очередь и подготовка к публикации</p>
          </Link>

          <Link href="/settings" className="p-6 rounded-lg border border-gray-800 bg-gray-900 hover:border-blue-500 transition-colors">
            <h3 className="text-xl font-semibold mb-2">Настройки</h3>
            <p className="text-gray-400">Конфигурация приложения</p>
          </Link>
        </div>
      </div>
    </div>
  );
}
