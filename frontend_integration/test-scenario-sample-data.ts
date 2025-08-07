// Sample Data for Testing Employer Essential Analysis Component
// This file provides realistic test data that matches the backend API response format

import { BackendAnalysisRequest, BackendAnalysisResult } from './employer-essential-analysis.service';

export const SAMPLE_ANALYSIS_REQUEST: BackendAnalysisRequest = {
  id: "test-analysis-123",
  analysis_level: "essential",
  perspective: "employer",
  status: "completed",
  created_at: "2025-05-24T10:00:00Z",
  updated_at: "2025-05-24T10:15:00Z",
  started_at: "2025-05-24T10:02:00Z",
  completed_at: "2025-05-24T10:15:00Z",
  overall_score: 85,
  summary: "Strong technology company with excellent growth potential and competitive benefits package.",
  credit_cost: 10,
  results: [
    {
      id: "result-profile-001",
      analysis_type: {
        id: "employer-profile-001",
        name: "Employer Profile Analysis",
        slug: "employer-profile",
        description: "Comprehensive analysis of employer characteristics and culture",
        component_type: "profile",
        analysis_level: "essential",
        perspective: "employer",
        credit_cost: 10
      },
      status: "completed",
      progress: 100,
      score: 85,
      result_data: {
        company_size: "Mid-size (100-500 employees)",
        industry: "Technology / Software Development",
        company_culture: "Innovation-focused with strong collaboration emphasis",
        leadership_style: "Participative and transformational leadership approach",
        work_environment: "Hybrid work model with flexible schedules",
        growth_stage: "Scaling phase with rapid expansion plans",
        benefits_package: {
          health_insurance: "Comprehensive health, dental, and vision coverage",
          retirement: "401(k) with 6% company matching",
          pto: "Unlimited PTO policy with encouraged usage",
          professional_development: "Annual $2,000 learning budget per employee",
          remote_work: "Full remote options available"
        },
        compensation_philosophy: "Market competitive with performance-based bonuses",
        diversity_initiatives: "Active diversity and inclusion programs",
        career_advancement: "Clear promotion paths with mentorship programs",
        technology_stack: ["React", "Node.js", "Python", "AWS", "Docker"],
        team_structure: "Cross-functional agile teams",
        performance_metrics: {
          employee_satisfaction: 4.2,
          retention_rate: 87,
          glassdoor_rating: 4.3,
          review_count: 156
        }
      },
      created_at: "2025-05-24T10:02:00Z",
      updated_at: "2025-05-24T10:15:00Z",
      started_at: "2025-05-24T10:02:00Z",
      completed_at: "2025-05-24T10:15:00Z",
      token_count: 2500,
      processing_time: 780,
      duration: "13m 0s"
    }
  ],
  duration: "13m 0s",
  completed_components: 1,
  total_components: 1
};

export const SAMPLE_IN_PROGRESS_ANALYSIS: BackendAnalysisRequest = {
  id: "test-analysis-456",
  analysis_level: "essential",
  perspective: "employer",
  status: "processing",
  created_at: "2025-05-24T11:00:00Z",
  updated_at: "2025-05-24T11:05:00Z",
  started_at: "2025-05-24T11:02:00Z",
  completed_at: null,
  overall_score: null,
  summary: null,
  credit_cost: 10,
  results: [
    {
      id: "result-profile-002",
      analysis_type: {
        id: "employer-profile-001",
        name: "Employer Profile Analysis",
        slug: "employer-profile",
        description: "Comprehensive analysis of employer characteristics and culture",
        component_type: "profile",
        analysis_level: "essential",
        perspective: "employer",
        credit_cost: 10
      },
      status: "processing",
      progress: 65,
      score: null,
      result_data: null,
      created_at: "2025-05-24T11:02:00Z",
      updated_at: "2025-05-24T11:05:00Z",
      started_at: "2025-05-24T11:02:00Z",
      completed_at: null,
      token_count: null,
      processing_time: null,
      duration: null
    }
  ],
  duration: null,
  completed_components: 0,
  total_components: 1
};

export const SAMPLE_FAILED_ANALYSIS: BackendAnalysisRequest = {
  id: "test-analysis-789",
  analysis_level: "essential",
  perspective: "employer",
  status: "failed",
  created_at: "2025-05-24T09:00:00Z",
  updated_at: "2025-05-24T09:03:00Z",
  started_at: "2025-05-24T09:01:00Z",
  completed_at: null,
  overall_score: null,
  summary: "Analysis failed due to insufficient job description content.",
  credit_cost: 10,
  results: [
    {
      id: "result-profile-003",
      analysis_type: {
        id: "employer-profile-001",
        name: "Employer Profile Analysis",
        slug: "employer-profile",
        description: "Comprehensive analysis of employer characteristics and culture",
        component_type: "profile",
        analysis_level: "essential",
        perspective: "employer",
        credit_cost: 10
      },
      status: "failed",
      progress: 25,
      score: null,
      result_data: {
        error: "Insufficient job description content for analysis. Please provide a more detailed job description (minimum 1000 characters)."
      },
      created_at: "2025-05-24T09:01:00Z",
      updated_at: "2025-05-24T09:03:00Z",
      started_at: "2025-05-24T09:01:00Z",
      completed_at: null,
      token_count: 150,
      processing_time: 120,
      duration: "2m 0s"
    }
  ],
  duration: "2m 0s",
  completed_components: 0,
  total_components: 1
};

// Test Scenarios for Component Testing
export interface TestScenario {
  name: string;
  description: string;
  analysisId: string;
  expectedData: BackendAnalysisRequest;
  expectedBehavior: string[];
}

export const TEST_SCENARIOS: TestScenario[] = [
  {
    name: "Completed Analysis",
    description: "Test with a successfully completed employer essential analysis",
    analysisId: "test-analysis-123",
    expectedData: SAMPLE_ANALYSIS_REQUEST,
    expectedBehavior: [
      "Should display employer profile data with charts",
      "Should show 100% completion progress",
      "Should display overall score of 85",
      "Should show company culture and benefits information",
      "Should not show loading spinner",
      "Should enable export functionality"
    ]
  },
  {
    name: "In Progress Analysis",
    description: "Test with an analysis currently being processed",
    analysisId: "test-analysis-456",
    expectedData: SAMPLE_IN_PROGRESS_ANALYSIS,
    expectedBehavior: [
      "Should show progress bar at 65%",
      "Should display loading spinner",
      "Should show 'Processing...' status",
      "Should automatically poll for updates",
      "Should not show analysis results yet",
      "Should disable export functionality"
    ]
  },
  {
    name: "Failed Analysis",
    description: "Test with a failed analysis showing error messages",
    analysisId: "test-analysis-789",
    expectedData: SAMPLE_FAILED_ANALYSIS,
    expectedBehavior: [
      "Should display error message about insufficient content",
      "Should show 'Failed' status with red indicator",
      "Should display retry button",
      "Should show partial progress (25%)",
      "Should not show analysis charts",
      "Should provide support contact information"
    ]
  }
];

// Mock Service for Testing
export class MockEmployerEssentialAnalysisService {
  getAnalysisById(id: string) {
    const scenario = TEST_SCENARIOS.find(s => s.analysisId === id);
    if (scenario) {
      return of(scenario.expectedData);
    } else {
      return throwError(() => new Error('Analysis not found'));
    }
  }

  // Mock polling for in-progress analysis
  startPolling(id: string) {
    if (id === 'test-analysis-456') {
      // Simulate progress updates
      return interval(2000).pipe(
        map(count => ({
          ...SAMPLE_IN_PROGRESS_ANALYSIS,
          results: [
            {
              ...SAMPLE_IN_PROGRESS_ANALYSIS.results[0],
              progress: Math.min(65 + count * 10, 100)
            }
          ]
        })),
        take(4) // Stop after 4 updates
      );
    }
    return of(null);
  }
}

// Usage Instructions for Testing:
/*
1. Replace the real service with MockEmployerEssentialAnalysisService in your test file
2. Navigate to the component with one of the test analysis IDs:
   - /document-analysis/analysis/employer-essential/test-analysis-123 (completed)
   - /document-analysis/analysis/employer-essential/test-analysis-456 (in progress)
   - /document-analysis/analysis/employer-essential/test-analysis-789 (failed)
3. Verify the expected behaviors listed for each scenario
4. Test real API integration by using actual analysis IDs from your backend
*/

// Example test file usage:
/*
// In your component test file:
import { MockEmployerEssentialAnalysisService, TEST_SCENARIOS } from './test-scenario-sample-data';

beforeEach(() => {
  TestBed.configureTestingModule({
    // ... other configuration
    providers: [
      { provide: EmployerEssentialAnalysisService, useClass: MockEmployerEssentialAnalysisService }
    ]
  });
});

it('should display completed analysis data', () => {
  const scenario = TEST_SCENARIOS[0]; // Completed analysis
  component.analysisId = scenario.analysisId;
  component.ngOnInit();
  
  expect(component.employerProfile).toBeTruthy();
  expect(component.loadingState.loading).toBeFalsy();
  // ... other assertions
});
*/