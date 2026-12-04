import { Component, input, ChangeDetectionStrategy } from '@angular/core';
import { Project } from '../../models/projects.data';

@Component({
  selector: 'app-projects-item',
  imports: [],
  templateUrl: './projects-item.html',
  changeDetection: ChangeDetectionStrategy.Eager,
  styleUrl: './projects-item.css',
})
export class ProjectsItem {
  project = input<Project>({ label: '', categories: [], content: '', link: '', visible: true });
}
