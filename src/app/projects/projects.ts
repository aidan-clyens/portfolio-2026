import { Component } from '@angular/core';
import { ProjectsTab } from '../projects-tab/projects-tab';
import { ProjectsItem } from '../projects-item/projects-item';

export interface ProjectsTabItem {
  label: string;
};

@Component({
  selector: 'app-projects',
  imports: [ProjectsTab, ProjectsItem],
  templateUrl: './projects.html',
  styleUrl: './projects.css',
})
export class Projects {
  items: ProjectsTabItem[] = [];

  constructor() {
    this.items = [
      { label: 'Tab 1' },
      { label: 'Tab 2' },
      { label: 'Tab 3' },
    ];
  }
}
