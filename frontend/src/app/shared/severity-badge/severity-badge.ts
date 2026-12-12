import { ChangeDetectionStrategy, Component, input } from '@angular/core';
import { Severity } from '../../core/models/resource.model';

@Component({
  selector: 'app-severity-badge',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `<span [class]="'badge ' + severity().toLowerCase()">{{ severity() }}</span>`,
  styles: `
    .badge { padding: 2px 8px; border-radius: 10px; font-size: 12px; font-weight: 600; }
    .high { background: #fde2e2; color: #b42318; }
    .medium { background: #fef0c7; color: #b54708; }
    .low { background: #dbeafe; color: #1d4ed8; }
    .none { background: #e5e7eb; color: #374151; }
  `,
})
export class SeverityBadge {
  severity = input.required<Severity>();
}