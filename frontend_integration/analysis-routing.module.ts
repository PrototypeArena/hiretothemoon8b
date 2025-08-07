import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { EmployerEssentialAnalysisComponent } from './employer-essential-analysis.component';

// Example routing configuration for the analysis feature
const routes: Routes = [
  {
    path: 'analysis',
    children: [
      {
        path: 'history',
        loadChildren: () => import('./analysis-history/analysis-history.module').then(m => m.AnalysisHistoryModule)
      },
      {
        path: 'new',
        loadChildren: () => import('./analysis-new/analysis-new.module').then(m => m.AnalysisNewModule)
      },
      {
        path: 'employer-essential/:id',
        component: EmployerEssentialAnalysisComponent,
        data: { 
          title: 'Employer Essential Analysis',
          breadcrumb: 'Analysis Results'
        }
      },
      {
        path: 'candidate-essential/:id',
        loadChildren: () => import('./candidate-essential/candidate-essential.module').then(m => m.CandidateEssentialModule)
      },
      {
        path: '',
        redirectTo: 'history',
        pathMatch: 'full'
      }
    ]
  },
  {
    path: '',
    redirectTo: '/analysis',
    pathMatch: 'full'
  }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class AnalysisRoutingModule { }