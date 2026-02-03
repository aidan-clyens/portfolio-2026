import { Component, input, } from '@angular/core';

export interface Project {
  label: string;
  categories: string[];
  content: string;
  visible: boolean;
};

@Component({
  selector: 'app-projects-item',
  imports: [],
  templateUrl: './projects-item.html',
  styleUrl: './projects-item.css',
})
export class ProjectsItem {
  project = input<Project>({ label: '', categories: [], content: '', visible: true });
}
