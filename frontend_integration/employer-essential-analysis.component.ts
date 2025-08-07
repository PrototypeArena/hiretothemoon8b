import { Component, OnInit, OnDestroy } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { Subject, takeUntil, switchMap, catchError, finalize } from 'rxjs';
import { of } from 'rxjs';

import { 
  EmployerEssentialAnalysisService, 
  EmployerProfileData, 
  SkillsAssessmentData,
  BackendAnalysisRequest,
  AnalysisLoadingState
} from './employer-essential-analysis.service';

@Component({
  selector: 'app-employer-essential-analysis',
  templateUrl: './employer-essential-analysis.component.html',
  styleUrls: ['./employer-essential-analysis.component.scss']
})
export class EmployerEssentialAnalysisComponent implements OnInit, OnDestroy {
  // Analysis Data
  analysisId: string | null = null;
  analysisData: BackendAnalysisRequest | null = null;
  employerProfile: EmployerProfileData | null = null;
  skillsAssessment: SkillsAssessmentData | null = null;

  // UI State
  loadingState: AnalysisLoadingState = { loading: false, error: null, progress: 0 };
  isPolling = false;
  showRawData = false; // For debugging

  // Component State
  private destroy$ = new Subject<void>();

  // Chart configurations
  skillsChartOptions: any = null;
  profileChartOptions: any = null;

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private analysisService: EmployerEssentialAnalysisService
  ) {}

  ngOnInit(): void {
    // Subscribe to loading state
    this.analysisService.loading$
      .pipe(takeUntil(this.destroy$))
      .subscribe(state => {
        this.loadingState = state;
      });

    // Get analysis ID from route parameters
    this.route.paramMap
      .pipe(
        takeUntil(this.destroy$),
        switchMap(params => {
          const id = params.get('id');
          if (!id) {
            this.handleError('No analysis ID provided in the URL');
            return of(null);
          }
          
          this.analysisId = id;
          return this.loadAnalysisData(id);
        })
      )
      .subscribe();
  }

  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }

  /**
   * Load analysis data from the backend
   */
  private loadAnalysisData(analysisId: string) {
    return this.analysisService.getAnalysisById(analysisId)
      .pipe(
        takeUntil(this.destroy$),
        catchError(error => {
          console.error('Error loading analysis:', error);
          this.handleError('Failed to load analysis data. Please try again.');
          return of(null);
        }),
        finalize(() => {
          // Stop any ongoing polling when switching analyses
          this.isPolling = false;
        })
      )
      .subscribe(analysis => {
        if (analysis) {
          this.processAnalysisData(analysis);
        }
      });
  }

  /**
   * Process the analysis data and transform it for the UI
   */
  private processAnalysisData(analysis: BackendAnalysisRequest): void {
    this.analysisData = analysis;

    // Check if analysis is still in progress
    if (this.analysisService.isAnalysisInProgress(analysis)) {
      this.startPolling();
      return;
    }

    // Check for errors
    if (this.analysisService.hasAnalysisErrors(analysis)) {
      this.handleError('Analysis completed with errors. Some components may not be available.');
    }

    // Transform data for UI components
    try {
      this.employerProfile = this.analysisService.transformToEmployerProfile(analysis);
      this.setupProfileChart();
    } catch (error) {
      console.warn('Could not load employer profile data:', error);
      this.employerProfile = null;
    }

    try {
      this.skillsAssessment = this.analysisService.transformToSkillsAssessment(analysis);
      this.setupSkillsChart();
    } catch (error) {
      console.warn('Could not load skills assessment data:', error);
      this.skillsAssessment = null;
    }
  }

  /**
   * Start polling for analysis updates
   */
  private startPolling(): void {
    if (this.isPolling || !this.analysisId) {
      return;
    }

    this.isPolling = true;
    
    this.analysisService.pollAnalysisProgress(this.analysisId)
      .pipe(
        takeUntil(this.destroy$),
        finalize(() => {
          this.isPolling = false;
        })
      )
      .subscribe({
        next: (analysis) => {
          this.processAnalysisData(analysis);
        },
        error: (error) => {
          console.error('Error polling analysis:', error);
          this.handleError('Error checking analysis progress. Please refresh the page.');
        }
      });
  }

  /**
   * Refresh the analysis data
   */
  refreshAnalysis(): void {
    if (this.analysisId) {
      this.loadAnalysisData(this.analysisId);
    }
  }

  /**
   * Navigate back to analysis list
   */
  goBackToList(): void {
    this.router.navigate(['/analysis/history']);
  }

  /**
   * Navigate to a new analysis
   */
  startNewAnalysis(): void {
    this.router.navigate(['/analysis/new']);
  }

  /**
   * Handle errors
   */
  private handleError(message: string): void {
    this.loadingState = {
      loading: false,
      error: message,
      progress: 0
    };
  }

  /**
   * Setup the profile radar chart
   */
  private setupProfileChart(): void {
    if (!this.employerProfile) {
      return;
    }

    // This would typically use a chart library like Chart.js or ng2-charts
    this.profileChartOptions = {
      type: 'radar',
      data: {
        labels: ['Company Size', 'Industry Knowledge', 'Culture', 'Leadership'],
        datasets: [{
          label: 'Employer Profile',
          data: [
            this.employerProfile.overallScore,
            this.employerProfile.overallScore,
            this.employerProfile.overallScore,
            this.employerProfile.overallScore
          ],
          backgroundColor: 'rgba(54, 162, 235, 0.2)',
          borderColor: 'rgba(54, 162, 235, 1)',
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          r: {
            beginAtZero: true,
            max: 100,
            ticks: {
              stepSize: 20
            }
          }
        }
      }
    };
  }

  /**
   * Setup the skills assessment chart
   */
  private setupSkillsChart(): void {
    if (!this.skillsAssessment) {
      return;
    }

    const technicalSkills = this.skillsAssessment.technicalSkills.slice(0, 5);
    const softSkills = this.skillsAssessment.softSkills.slice(0, 5);

    this.skillsChartOptions = {
      type: 'bar',
      data: {
        labels: [...technicalSkills.map(s => s.skill), ...softSkills.map(s => s.skill)],
        datasets: [
          {
            label: 'Technical Skills',
            data: [...technicalSkills.map(s => s.score), ...new Array(softSkills.length).fill(0)],
            backgroundColor: 'rgba(255, 99, 132, 0.6)',
            borderColor: 'rgba(255, 99, 132, 1)',
            borderWidth: 1
          },
          {
            label: 'Soft Skills',
            data: [...new Array(technicalSkills.length).fill(0), ...softSkills.map(s => s.score)],
            backgroundColor: 'rgba(54, 162, 235, 0.6)',
            borderColor: 'rgba(54, 162, 235, 1)',
            borderWidth: 1
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          y: {
            beginAtZero: true,
            max: 100
          }
        }
      }
    };
  }

  /**
   * Get progress status text
   */
  getProgressStatus(): string {
    if (!this.analysisData) {
      return 'Loading...';
    }

    const progress = this.analysisService.getAnalysisProgress(this.analysisData);
    
    if (this.analysisService.isAnalysisComplete(this.analysisData)) {
      return 'Analysis Complete';
    }
    
    if (this.analysisService.isAnalysisInProgress(this.analysisData)) {
      return `Processing... ${progress}%`;
    }
    
    if (this.analysisService.hasAnalysisErrors(this.analysisData)) {
      return 'Analysis Failed';
    }
    
    return `Status: ${this.analysisData.status}`;
  }

  /**
   * Get progress percentage for progress bar
   */
  getProgressPercentage(): number {
    if (!this.analysisData) {
      return 0;
    }
    return this.analysisService.getAnalysisProgress(this.analysisData);
  }

  /**
   * Check if data is available for display
   */
  hasDataToDisplay(): boolean {
    return !!(this.employerProfile || this.skillsAssessment);
  }

  /**
   * Check if analysis is loading or processing
   */
  isAnalysisLoading(): boolean {
    return this.loadingState.loading || 
           this.isPolling || 
           (this.analysisData && this.analysisService.isAnalysisInProgress(this.analysisData));
  }

  /**
   * Toggle raw data view for debugging
   */
  toggleRawDataView(): void {
    this.showRawData = !this.showRawData;
  }

  /**
   * Get skill level badge class
   */
  getSkillLevelClass(level: string): string {
    switch (level.toLowerCase()) {
      case 'expert': return 'badge-success';
      case 'advanced': return 'badge-info';
      case 'intermediate': return 'badge-warning';
      default: return 'badge-secondary';
    }
  }

  /**
   * Get importance badge class
   */
  getImportanceClass(importance: string): string {
    switch (importance.toLowerCase()) {
      case 'critical': return 'badge-danger';
      case 'high': return 'badge-warning';
      case 'medium': return 'badge-info';
      default: return 'badge-secondary';
    }
  }
}