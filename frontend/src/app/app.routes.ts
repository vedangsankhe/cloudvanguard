import { Routes } from '@angular/router';

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'resources' },
  {
    path: 'resources',
    loadComponent: () =>
      import('./features/resources/resource-list/resource-list').then((m) => m.ResourceList),
  },
  {
    path: 'resources/:id',
    loadComponent: () =>
      import('./features/resources/resource-detail/resource-detail').then((m) => m.ResourceDetail),
  },
];
