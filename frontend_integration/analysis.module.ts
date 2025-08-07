import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';
import { HttpClientModule } from '@angular/common/http';

// Routing
import { AnalysisRoutingModule } from './analysis-routing.module';

// Components
import { EmployerEssentialAnalysisComponent } from './employer-essential-analysis.component';

// Services
import { EmployerEssentialAnalysisService } from './employer-essential-analysis.service';

// Syncfusion Charts - using our wrapper module
import { ChartsModule } from './charts.module';

@NgModule({
  declarations: [
    EmployerEssentialAnalysisComponent
  ],
  imports: [
    CommonModule,
    FormsModule,
    ReactiveFormsModule,
    HttpClientModule,
    AnalysisRoutingModule,
    ChartsModule
  ],
  providers: [
    EmployerEssentialAnalysisService
    // Chart services are now provided by ChartsModule
  ]
})
export class AnalysisModule { }

// Usage example in app.module.ts:
/*
import { AnalysisModule } from './analysis/analysis.module';

@NgModule({
  imports: [
    // ... other imports
    AnalysisModule
  ],
  // ...
})
export class AppModule { }
*/