import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable, BehaviorSubject, throwError } from 'rxjs';
import { map, catchError, tap } from 'rxjs/operators';
import { environment } from '../../../environments/environment';

// Backend API Response Interfaces
export interface BackendAnalysisResult {
  id: string;
  analysis_type: {
    id: string;
    name: string;
    slug: string;
    description: string;
    component_type: string;
    analysis_level: string;
    perspective: string;
    credit_cost: number;
  };
  status: 'pending' | 'processing' | 'completed' | 'failed' | 'cancelled';
  progress: number;
  score: number | null;
  result_data: any;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  token_count: number | null;
  processing_time: number | null;
  duration: string | null;
}

export interface BackendAnalysisRequest {
  id: string;
  analysis_level: 'essential';
  perspective: 'employer' | 'candidate' | 'both';
  status: 'pending' | 'processing' | 'completed' | 'failed' | 'cancelled' | 'draft';
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  overall_score: number | null;
  summary: string | null;
  credit_cost: number;
  results: BackendAnalysisResult[];
  duration: string | null;
  completed_components: number;
  total_components: number;
}

// Frontend Component Interfaces
export interface EmployerProfileData {
  companySize: string;
  industry: string;
  companyCulture: string;
  leadershipStyle: string;
  overallScore: number;
  summary: string;
  detailedAnalysis: {
    strengths: string[];
    areas_for_improvement: string[];
    recommendations: string[];
  };
}

export interface SkillsAssessmentData {
  technicalSkills: Array<{
    skill: string;
    level: 'Beginner' | 'Intermediate' | 'Advanced' | 'Expert';
    importance: 'Low' | 'Medium' | 'High' | 'Critical';
    score: number;
  }>;
  softSkills: Array<{
    skill: string;
    level: 'Beginner' | 'Intermediate' | 'Advanced' | 'Expert';
    importance: 'Low' | 'Medium' | 'High' | 'Critical';
    score: number;
  }>;
  overallScore: number;
  summary: string;
  detailedAnalysis: {
    strengths: string[];
    gaps: string[];
    recommendations: string[];
  };
}

export interface AnalysisLoadingState {
  loading: boolean;
  error: string | null;
  progress: number;
}

@Injectable({
  providedIn: 'root'
})
export class EmployerEssentialAnalysisService {
  private readonly baseUrl = `${environment.apiUrl}/analysis`;
  private loadingSubject = new BehaviorSubject<AnalysisLoadingState>({
    loading: false,
    error: null,
    progress: 0
  });

  public loading$ = this.loadingSubject.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Get analysis results by ID from the backend
   */
  getAnalysisById(analysisId: string): Observable<BackendAnalysisRequest> {
    this.setLoading(true);
    
    const headers = this.getAuthHeaders();
    
    return this.http.get<BackendAnalysisRequest>(`${this.baseUrl}/request/${analysisId}/`, { headers })
      .pipe(
        tap(response => {
          const progress = response.completed_components && response.total_components 
            ? (response.completed_components / response.total_components) * 100 
            : 0;
          this.setLoading(false, null, progress);
        }),
        catchError(error => {
          this.setLoading(false, this.getErrorMessage(error));
          return throwError(error);
        })
      );
  }

  /**
   * Get user's analysis history
   */
  getAnalysisHistory(filters?: { 
    status?: string; 
    perspective?: string; 
    limit?: number; 
    offset?: number 
  }): Observable<{ count: number; results: BackendAnalysisRequest[] }> {
    this.setLoading(true);
    
    const headers = this.getAuthHeaders();
    let params: any = {
      perspective: 'employer' // Filter for employer analyses only
    };
    
    if (filters) {
      if (filters.status) params.status = filters.status;
      if (filters.limit) params.limit = filters.limit.toString();
      if (filters.offset) params.offset = filters.offset.toString();
    }

    const queryString = new URLSearchParams(params).toString();
    
    return this.http.get<{ count: number; results: BackendAnalysisRequest[] }>(
      `${this.baseUrl}/history/?${queryString}`, 
      { headers }
    ).pipe(
      tap(() => this.setLoading(false)),
      catchError(error => {
        this.setLoading(false, this.getErrorMessage(error));
        return throwError(error);
      })
    );
  }

  /**
   * Poll for analysis updates (for real-time progress)
   */
  pollAnalysisProgress(analysisId: string, intervalMs: number = 5000): Observable<BackendAnalysisRequest> {
    return new Observable(observer => {
      const poll = () => {
        this.getAnalysisById(analysisId).subscribe({
          next: (analysis) => {
            observer.next(analysis);
            
            // Stop polling if analysis is complete
            if (['completed', 'failed', 'cancelled'].includes(analysis.status)) {
              observer.complete();
            } else {
              setTimeout(poll, intervalMs);
            }
          },
          error: (error) => observer.error(error)
        });
      };
      
      poll(); // Start polling immediately
    });
  }

  /**
   * Transform backend analysis to employer profile data
   */
  transformToEmployerProfile(analysis: BackendAnalysisRequest): EmployerProfileData {
    // Find the employer profile result
    const profileResult = analysis.results.find(
      result => result.analysis_type.slug === 'employer-profile' && result.status === 'completed'
    );

    if (!profileResult || !profileResult.result_data) {
      throw new Error('Employer profile analysis not found or incomplete');
    }

    const data = profileResult.result_data;
    
    return {
      companySize: data.company_size || 'Not specified',
      industry: data.industry || 'Not specified',
      companyCulture: data.company_culture || 'Not specified',
      leadershipStyle: data.leadership_style || 'Not specified',
      overallScore: profileResult.score || 0,
      summary: data.summary || analysis.summary || 'No summary available',
      detailedAnalysis: {
        strengths: data.strengths || [],
        areas_for_improvement: data.areas_for_improvement || data.weaknesses || [],
        recommendations: data.recommendations || []
      }
    };
  }

  /**
   * Transform backend analysis to skills assessment data
   */
  transformToSkillsAssessment(analysis: BackendAnalysisRequest): SkillsAssessmentData {
    // Find the skills result
    const skillsResult = analysis.results.find(
      result => result.analysis_type.slug === 'employer-skills' && result.status === 'completed'
    );

    if (!skillsResult || !skillsResult.result_data) {
      throw new Error('Skills analysis not found or incomplete');
    }

    const data = skillsResult.result_data;
    
    return {
      technicalSkills: this.transformSkillsArray(data.technical_skills || []),
      softSkills: this.transformSkillsArray(data.soft_skills || []),
      overallScore: skillsResult.score || 0,
      summary: data.summary || 'No summary available',
      detailedAnalysis: {
        strengths: data.strengths || [],
        gaps: data.gaps || data.weaknesses || [],
        recommendations: data.recommendations || []
      }
    };
  }

  /**
   * Check if analysis is still in progress
   */
  isAnalysisInProgress(analysis: BackendAnalysisRequest): boolean {
    return ['pending', 'processing'].includes(analysis.status);
  }

  /**
   * Check if analysis is complete
   */
  isAnalysisComplete(analysis: BackendAnalysisRequest): boolean {
    return analysis.status === 'completed' && 
           analysis.results.every(result => result.status === 'completed');
  }

  /**
   * Check if analysis has errors
   */
  hasAnalysisErrors(analysis: BackendAnalysisRequest): boolean {
    return analysis.status === 'failed' || 
           analysis.results.some(result => result.status === 'failed');
  }

  /**
   * Get analysis progress percentage
   */
  getAnalysisProgress(analysis: BackendAnalysisRequest): number {
    if (analysis.completed_components && analysis.total_components) {
      return Math.round((analysis.completed_components / analysis.total_components) * 100);
    }
    return 0;
  }

  // Private helper methods
  private getAuthHeaders(): HttpHeaders {
    const token = localStorage.getItem('access_token') || sessionStorage.getItem('access_token');
    return new HttpHeaders({
      'Authorization': token ? `Bearer ${token}` : '',
      'Content-Type': 'application/json'
    });
  }

  private setLoading(loading: boolean, error: string | null = null, progress: number = 0): void {
    this.loadingSubject.next({ loading, error, progress });
  }

  private getErrorMessage(error: any): string {
    if (error.error?.error) {
      return error.error.error;
    }
    if (error.error?.message) {
      return error.error.message;
    }
    if (error.message) {
      return error.message;
    }
    return 'An unexpected error occurred while loading the analysis.';
  }

  private transformSkillsArray(skills: any[]): Array<{
    skill: string;
    level: 'Beginner' | 'Intermediate' | 'Advanced' | 'Expert';
    importance: 'Low' | 'Medium' | 'High' | 'Critical';
    score: number;
  }> {
    return skills.map(skill => ({
      skill: skill.name || skill.skill || 'Unknown Skill',
      level: this.normalizeSkillLevel(skill.level),
      importance: this.normalizeImportance(skill.importance),
      score: skill.score || skill.rating || 0
    }));
  }

  private normalizeSkillLevel(level: string): 'Beginner' | 'Intermediate' | 'Advanced' | 'Expert' {
    if (!level) return 'Beginner';
    const normalized = level.toLowerCase();
    if (normalized.includes('expert') || normalized.includes('advanced')) return 'Expert';
    if (normalized.includes('advanced')) return 'Advanced';
    if (normalized.includes('intermediate') || normalized.includes('mid')) return 'Intermediate';
    return 'Beginner';
  }

  private normalizeImportance(importance: string): 'Low' | 'Medium' | 'High' | 'Critical' {
    if (!importance) return 'Medium';
    const normalized = importance.toLowerCase();
    if (normalized.includes('critical') || normalized.includes('essential')) return 'Critical';
    if (normalized.includes('high') || normalized.includes('important')) return 'High';
    if (normalized.includes('low') || normalized.includes('nice')) return 'Low';
    return 'Medium';
  }
}