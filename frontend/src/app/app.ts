import { Component, inject } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { HealthService } from './core/api/health.service';
import { ResourceList } from './features/resources/resource-list/resource-list';

@Component({
  selector: 'app-root',
  imports: [ResourceList],
  template: `
    <h1>CloudVanguard</h1>
    <p>API says: {{ health()?.status ?? 'connecting...' }}</p>
    <app-resource-list />
  `,
})
export class App {
  private healthService = inject(HealthService);
  health = toSignal(this.healthService.getHealth());
}