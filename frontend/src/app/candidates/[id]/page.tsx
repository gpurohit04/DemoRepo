'use client';

import { useEffect, useState } from 'react';
import { useRouter, useParams } from 'next/navigation';
import api from '@/lib/api';
import type { CandidateWithEvaluation } from '@/types';
import Link from 'next/link';

export default function CandidateDetailPage() {
  const router = useRouter();
  const params = useParams();
  const [data, setData] = useState<CandidateWithEvaluation | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (!token) {
      router.push('/login');
      return;
    }

    fetchCandidate();
  }, [params.id]);

  const fetchCandidate = async () => {
    try {
      const response = await api.get(`/candidates/${params.id}`);
      setData(response.data);
    } catch (error) {
      console.error('Failed to fetch candidate:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-xl text-gray-600">Candidate not found</p>
          <Link href="/dashboard" className="mt-4 inline-block text-primary-600">
            Back to Dashboard
          </Link>
        </div>
      </div>
    );
  }

  const getScoreColor = (score: number) => {
    if (score >= 70) return 'bg-green-100 text-green-800 border-green-300';
    if (score >= 50) return 'bg-yellow-100 text-yellow-800 border-yellow-300';
    return 'bg-red-100 text-red-800 border-red-300';
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <Link href="/dashboard" className="text-primary-600 hover:text-primary-800">
                ← Back to Dashboard
              </Link>
            </div>
          </div>
        </div>
      </nav>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="bg-white shadow overflow-hidden sm:rounded-lg">
          <div className="px-4 py-5 sm:px-6">
            <h3 className="text-2xl leading-6 font-bold text-gray-900">
              {data.candidate.name || 'Candidate Details'}
            </h3>
            <p className="mt-1 max-w-2xl text-sm text-gray-500">{data.candidate.email}</p>
          </div>

          {data.evaluation && (
            <div className="border-t border-gray-200 px-4 py-5 sm:px-6">
              <div className={`border-2 rounded-lg p-6 ${getScoreColor(data.evaluation.match_score)}`}>
                <div className="text-center">
                  <p className="text-5xl font-bold">{Math.round(data.evaluation.match_score)}%</p>
                  <p className="text-sm font-medium mt-2">Overall Match Score</p>
                </div>
              </div>

              <div className="mt-6 grid grid-cols-1 gap-6">
                <div>
                  <h4 className="text-lg font-medium text-gray-900 mb-2">AI Analysis Summary</h4>
                  <p className="text-gray-700">{data.evaluation.summary}</p>
                </div>

                <div>
                  <h4 className="text-lg font-medium text-gray-900 mb-2">Recommended Action</h4>
                  <p className="text-gray-700 font-semibold">{data.evaluation.recommended_action}</p>
                </div>

                {data.evaluation.matched_skills && data.evaluation.matched_skills.length > 0 && (
                  <div>
                    <h4 className="text-lg font-medium text-gray-900 mb-2">Matched Skills</h4>
                    <div className="flex flex-wrap gap-2">
                      {data.evaluation.matched_skills.map((skill, index) => (
                        <span
                          key={index}
                          className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm"
                        >
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                )}

                {data.evaluation.missing_skills && data.evaluation.missing_skills.length > 0 && (
                  <div>
                    <h4 className="text-lg font-medium text-gray-900 mb-2">Missing Skills</h4>
                    <div className="flex flex-wrap gap-2">
                      {data.evaluation.missing_skills.map((skill, index) => (
                        <span
                          key={index}
                          className="px-3 py-1 bg-red-100 text-red-800 rounded-full text-sm"
                        >
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}

          <div className="border-t border-gray-200 px-4 py-5 sm:p-0">
            <dl className="sm:divide-y sm:divide-gray-200">
              <div className="py-4 sm:py-5 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6">
                <dt className="text-sm font-medium text-gray-500">Position Applied</dt>
                <dd className="mt-1 text-sm text-gray-900 sm:mt-0 sm:col-span-2">
                  {data.job_description.title}
                </dd>
              </div>
              {data.candidate.phone && (
                <div className="py-4 sm:py-5 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6">
                  <dt className="text-sm font-medium text-gray-500">Phone</dt>
                  <dd className="mt-1 text-sm text-gray-900 sm:mt-0 sm:col-span-2">
                    {data.candidate.phone}
                  </dd>
                </div>
              )}
              <div className="py-4 sm:py-5 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6">
                <dt className="text-sm font-medium text-gray-500">Status</dt>
                <dd className="mt-1 text-sm text-gray-900 sm:mt-0 sm:col-span-2">
                  {data.candidate.status.replace('_', ' ').toUpperCase()}
                </dd>
              </div>
              <div className="py-4 sm:py-5 sm:grid sm:grid-cols-3 sm:gap-4 sm:px-6">
                <dt className="text-sm font-medium text-gray-500">Applied Date</dt>
                <dd className="mt-1 text-sm text-gray-900 sm:mt-0 sm:col-span-2">
                  {new Date(data.candidate.created_at).toLocaleDateString()}
                </dd>
              </div>
            </dl>
          </div>
        </div>

        <div className="mt-6 bg-white shadow overflow-hidden sm:rounded-lg p-6">
          <h4 className="text-lg font-medium text-gray-900 mb-4">Job Description</h4>
          <p className="text-gray-700 whitespace-pre-wrap">{data.job_description.description}</p>
          {data.job_description.required_skills && (
            <div className="mt-4">
              <h5 className="font-medium text-gray-900">Required Skills:</h5>
              <p className="text-gray-700">{data.job_description.required_skills}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
