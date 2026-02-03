import { Component, input } from '@angular/core';
import { Project } from '../projects/projects.data';

@Component({
  selector: 'app-projects-item',
  imports: [],
  templateUrl: './projects-item.html',
  styleUrl: './projects-item.css',
})
export class ProjectsItem {
  project = input<Project>({ label: '', categories: [], content: '', link: '', visible: true });
}
