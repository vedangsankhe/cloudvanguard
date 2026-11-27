import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { toSignal } from '@angular/core/rxjs-interop';
import { ResourceService } from '../../../core/api/resource.service';

@Component({
  imports: [CurrencyPipe],
  selector: 'app-resource-list',
  styleUrl: './resource-list.scss',
  templateUrl: './resource-list.html',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ResourceList {
  private resourceService = inject(ResourceService);
  resources = toSignal(this.resourceService.getResources());

}
