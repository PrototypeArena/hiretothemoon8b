import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ChartsModule } from './charts.module';

/**
 * CORRECTED: Standalone component properly using Syncfusion charts
 * 
 * The key fix is importing ChartsModule instead of trying to import ChartComponent directly.
 * ChartComponent is not standalone and cannot be imported directly into standalone components.
 */
@Component({
  selector: 'app-employer-essential-results',
  standalone: true,
  imports: [
    CommonModule,
    ChartsModule  // Import the wrapper module, NOT ChartComponent directly
  ],
  template: `
    <div class="results-container">
      <h2>Employer Essential Analysis Results</h2>
      
      <!-- Profile Score Chart -->
      <div class="chart-section">
        <h3>Profile Score Overview</h3>
        <ejs-chart 
          id="profileChart" 
          [primaryXAxis]="primaryXAxis" 
          [primaryYAxis]="primaryYAxis"
          [title]="chartTitle">
          <e-series-collection>
            <e-series 
              [dataSource]="profileData" 
              type="Column" 
              xName="category" 
              yName="score"
              name="Profile Score">
            </e-series>
          </e-series-collection>
        </ejs-chart>
      </div>

      <!-- Skills Assessment Pie Chart -->
      <div class="chart-section">
        <h3>Skills Distribution</h3>
        <ejs-accumulationchart id="skillsChart">
          <e-accumulation-series-collection>
            <e-accumulation-series 
              [dataSource]="skillsData" 
              type="Pie" 
              xName="skill" 
              yName="percentage"
              [dataLabel]="dataLabel">
            </e-accumulation-series>
          </e-accumulation-series-collection>
        </ejs-accumulationchart>
      </div>

      <!-- Performance Trends Line Chart -->
      <div class="chart-section">
        <h3>Performance Trends</h3>
        <ejs-chart 
          id="trendsChart" 
          [primaryXAxis]="trendXAxis" 
          [primaryYAxis]="primaryYAxis">
          <e-series-collection>
            <e-series 
              [dataSource]="trendsData" 
              type="Line" 
              xName="month" 
              yName="performance"
              name="Performance"
              [marker]="marker">
            </e-series>
          </e-series-collection>
        </ejs-chart>
      </div>
    </div>
  `,
  styles: [`
    .results-container {
      padding: 20px;
    }
    
    .chart-section {
      margin-bottom: 40px;
      padding: 20px;
      border: 1px solid #e0e0e0;
      border-radius: 8px;
    }
    
    .chart-section h3 {
      margin-bottom: 20px;
      color: #333;
    }
  `]
})
export class EmployerEssentialResultsComponent implements OnInit {
  
  // Chart configuration
  public primaryXAxis: Object = {
    valueType: 'Category',
    title: 'Categories'
  };
  
  public primaryYAxis: Object = {
    title: 'Score',
    minimum: 0,
    maximum: 100,
    interval: 20
  };
  
  public trendXAxis: Object = {
    valueType: 'Category',
    title: 'Time Period'
  };
  
  public chartTitle: string = 'Employer Profile Analysis';
  
  public dataLabel: Object = {
    visible: true,
    name: 'skill',
    position: 'Outside'
  };
  
  public marker: Object = {
    visible: true,
    width: 8,
    height: 8
  };

  // Sample data - replace with actual data from your service
  public profileData: Object[] = [
    { category: 'Leadership', score: 85 },
    { category: 'Communication', score: 92 },
    { category: 'Technical', score: 78 },
    { category: 'Culture Fit', score: 88 },
    { category: 'Experience', score: 90 }
  ];

  public skillsData: Object[] = [
    { skill: 'Technical Skills', percentage: 40 },
    { skill: 'Soft Skills', percentage: 35 },
    { skill: 'Leadership', percentage: 15 },
    { skill: 'Domain Knowledge', percentage: 10 }
  ];

  public trendsData: Object[] = [
    { month: 'Jan', performance: 75 },
    { month: 'Feb', performance: 80 },
    { month: 'Mar', performance: 85 },
    { month: 'Apr', performance: 82 },
    { month: 'May', performance: 88 },
    { month: 'Jun', performance: 92 }
  ];

  constructor() { }

  ngOnInit(): void {
    // Initialize component data here
    console.log('Employer Essential Results Component initialized');
  }

  /**
   * Method to update chart data dynamically
   */
  updateChartData(newData: any): void {
    this.profileData = newData.profileData || this.profileData;
    this.skillsData = newData.skillsData || this.skillsData;
    this.trendsData = newData.trendsData || this.trendsData;
  }
}