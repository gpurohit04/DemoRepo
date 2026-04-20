'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { logout } from '@/lib/auth';
import api from '@/lib/api';
import type { CandidateWithEvaluation, JobDescription } from '@/types';
import Link from 'next/link';

export default function DashboardPage() {
  const router = useRouter();
  const [candidates, setCandidates] = useState<CandidateWithEvaluation[]>([]);
  const [jobDescriptions, setJobDescriptions] = useState<JobDescription[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedJob, setSelectedJob] = useState<number | null>(null);

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (!token) {
      router.push('/login');
      return;
    }

    fetchData();
  }, [selectedJob]);

  const fetchData = async () => {
    try {
      const [candidatesRes, jobsRes] = await Promise.all([
        api.get('/candidates/', {
          params: selectedJob ? { job_description_id: selectedJob } : {}
        }),
        api.get('/job-descriptions/')
      ]);

      setCandidates(candidatesRes.data);
      setJobDescriptions(jobsRes.data);
    } catch (error) {
      console.error('Failed to fetch data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    logout();
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'shortlisted':
        return 'bg-green-100 text-green-800';
      case 'under_review':
        return 'bg-yellow-100 text-yellow-800';
      case 'rejected':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  const getScoreColor = (score: number) => {
    if (score >= 70) return 'text-green-600';
    if (score >= 50) return 'text-yellow-600';
    return 'text-red-600';
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-bold text-gray-900">AI Resume Screening Dashboard</h1>
            </div>
            <div className="flex items-center space-x-4">
              <Link
                href="/job-descriptions"
                className="px-4 py-2 border border-primary-600 text-primary-600 rounded-md hover:bg-primary-50"
              >
                Manage Jobs
              </Link>
              <Link
                href="/upload"
                className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
              >
                Upload Resume
              </Link>
              <button
                onClick={handleLogout}
                className="px-4 py-2 text-gray-700 hover:text-gray-900"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-6">
          <label htmlFor="job-filter" className="block text-sm font-medium text-gray-700 mb-2">
            Filter by Job Description
          </label>
          <select
            id="job-filter"
            value={selectedJob || ''}
            onChange={(e) => setSelectedJob(e.target.value ? Number(e.target.value) : null)}
            className="block w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-primary-500 focus:border-primary-500"
          >
            <option value="">All Jobs</option>
            {jobDescriptions.map((job) => (
              <option key={job.id} value={job.id}>
                {job.title}
              </option>
            ))}
          </select>
        </div>

        <div className="bg-white shadow overflow-hidden sm:rounded-lg">
          <div className="px-4 py-5 sm:px-6">
            <h3 className="text-lg leading-6 font-medium text-gray-900">
              Candidates ({candidates.length})
            </h3>
          </div>
          <div className="border-t border-gray-200">
            {candidates.length === 0 ? (
              <div className="text-center py-12">
                <p className="text-gray-500">No candidates found.</p>
                <Link
                  href="/upload"
                  className="mt-4 inline-block px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
                >
                  Upload First Resume
                </Link>
              </div>
            ) : (
              <ul className="divide-y divide-gray-200">
                {candidates.map((item) => (
                  <li key={item.candidate.id}>
                    <Link
                      href={`/candidates/${item.candidate.id}`}
                      className="block hover:bg-gray-50 transition"
                    >
                      <div className="px-4 py-4 sm:px-6">
                        <div className="flex items-center justify-between">
                          <div className="flex-1">
                            <p className="text-sm font-medium text-primary-600 truncate">
                              {item.candidate.name || item.candidate.email}
                            </p>
                            <p className="text-sm text-gray-500">
                              {item.job_description.title}
                            </p>
                          </div>
                          <div className="ml-2 flex-shrink-0 flex items-center space-x-4">
                            {item.evaluation && (
                              <div className="text-center">
                                <p className={`text-2xl font-bold ${getScoreColor(item.evaluation.match_score)}`}>
                                  {Math.round(item.evaluation.match_score)}%
                                </p>
                                <p className="text-xs text-gray-500">Match Score</p>
                              </div>
                            )}
                            <span
                              className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${getStatusColor(
                                item.candidate.status
                              )}`}
                            >
                              {item.candidate.status.replace('_', ' ')}
                            </span>
                          </div>
                        </div>
                        {item.evaluation && (
                          <div className="mt-2">
                            <p className="text-sm text-gray-600 line-clamp-2">
                              {item.evaluation.summary}
                            </p>
                          </div>
                        )}
                      </div>
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
