import { ChangeDetectionStrategy, Component, computed, inject } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { toSignal } from '@angular/core/rxjs-interop';
import { RouterLink } from '@angular/router';
import { ResourceService } from '../../../core/api/resource.service';
import { SeverityBadge } from '../../../shared/severity-badge/severity-badge';

@Component({
  selector: 'app-resource-list',
  imports: [CurrencyPipe, RouterLink, SeverityBadge],
  templateUrl: './resource-list.html',
  styleUrl: './resource-list.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ResourceList {
  private resourceService = inject(ResourceService);
  resources = toSignal(this.resourceService.getResources());

  totalCost = computed(() =>
    (this.resources() ?? []).reduce((sum, r) => sum + r.monthly_cost_usd, 0),
  );
  potentialSavings = computed(() =>
    (this.resources() ?? []).reduce((sum, r) => sum + r.estimated_monthly_saving, 0),
  );
  wastefulCount = computed(() => (this.resources() ?? []).filter((r) => r.is_wasteful).length);
}