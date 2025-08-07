import { NgModule } from '@angular/core';
import { ChartModule, ChartAllModule } from '@syncfusion/ej2-angular-charts';
import { 
  CategoryService, 
  LineSeriesService, 
  ColumnSeriesService, 
  DataLabelService,
  LegendService,
  TooltipService,
  SplineSeriesService,
  AreaSeriesService,
  StepLineSeriesService,
  ScatterSeriesService,
  BubbleSeriesService,
  StackingColumnSeriesService,
  StackingAreaSeriesService,
  RangeColumnSeriesService,
  HistogramSeriesService,
  ParetoSeriesService,
  BoxAndWhiskerSeriesService,
  WaterfallSeriesService,
  ErrorBarService,
  TrendlineService,
  ScrollBarService,
  ZoomService,
  ExportService,
  SelectionService,
  HighlightService,
  AccumulationChartModule,
  PieSeriesService,
  AccumulationDataLabelService,
  AccumulationTooltipService,
  AccumulationLegendService,
  FunnelSeriesService,
  PyramidSeriesService
} from '@syncfusion/ej2-angular-charts';

/**
 * ChartsModule - A wrapper module for Syncfusion charts
 * 
 * This module can be imported by both standalone components and traditional modules
 * to access Syncfusion chart functionality.
 * 
 * Usage in standalone component:
 * @Component({
 *   standalone: true,
 *   imports: [ChartsModule, CommonModule],
 *   // ...
 * })
 * 
 * Usage in traditional module:
 * @NgModule({
 *   imports: [ChartsModule],
 *   // ...
 * })
 */
@NgModule({
  imports: [
    ChartModule,
    ChartAllModule,
    AccumulationChartModule
  ],
  exports: [
    ChartModule,
    ChartAllModule,
    AccumulationChartModule
  ],
  providers: [
    // Chart Services
    CategoryService,
    LineSeriesService,
    ColumnSeriesService,
    DataLabelService,
    LegendService,
    TooltipService,
    SplineSeriesService,
    AreaSeriesService,
    StepLineSeriesService,
    ScatterSeriesService,
    BubbleSeriesService,
    StackingColumnSeriesService,
    StackingAreaSeriesService,
    RangeColumnSeriesService,
    HistogramSeriesService,
    ParetoSeriesService,
    BoxAndWhiskerSeriesService,
    WaterfallSeriesService,
    ErrorBarService,
    TrendlineService,
    ScrollBarService,
    ZoomService,
    ExportService,
    SelectionService,
    HighlightService,
    
    // Accumulation Chart Services
    PieSeriesService,
    AccumulationDataLabelService,
    AccumulationTooltipService,
    AccumulationLegendService,
    FunnelSeriesService,
    PyramidSeriesService
  ]
})
export class ChartsModule { }