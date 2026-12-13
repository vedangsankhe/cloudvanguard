import { Component, inject } from '@angular/core';
import { toSignal } from '@angular/core/rxjs-interop';
import { RouterOutlet } from '@angular/router';
import { HealthService } from './core/api/health.service';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet],
  template: `
    <h1>CloudVanguard</h1>
    <p>API: {{ health()?.status ?? 'connecting...' }}</p>
    <router-outlet />
  `,
})
export class App {
  private healthService = inject(HealthService);
  health = toSignal(this.healthService.getHealth());
}