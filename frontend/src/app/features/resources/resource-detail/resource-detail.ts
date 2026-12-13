import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { toObservable, toSignal } from '@angular/core/rxjs-interop';
import { RouterLink } from '@angular/router';
import { switchMap } from 'rxjs';
import { ResourceService } from '../../../core/api/resource.service';
import { SeverityBadge } from '../../../shared/severity-badge/severity-badge';

@Component({
  selector: 'app-resource-detail',
  imports: [CurrencyPipe, RouterLink, SeverityBadge],
  changeDetection: ChangeDetectionStrategy.OnPush,
  templateUrl: './resource-detail.html',
})
export class ResourceDetail {
  private resourceService = inject(ResourceService);

  id = input.required<string>();

  resource = toSignal(
    toObservable(this.id).pipe(
      switchMap((id) => this.resourceService.getResource(Number(id))),
    ),
  );
}