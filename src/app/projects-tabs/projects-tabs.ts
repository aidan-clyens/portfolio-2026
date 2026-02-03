import { Component } from '@angular/core';

export interface ProjectsTabsItem {
  label: string;
};

@Component({
  selector: 'app-projects-tabs',
  imports: [],
  templateUrl: './projects-tabs.html',
  styleUrl: './projects-tabs.css',
})
export class ProjectsTabs {
  items: ProjectsTabsItem[] = [];

  constructor() {
    this.items = [
      { label: 'Tab 1' },
      { label: 'Tab 2' },
      { label: 'Tab 3' },
    ];
  }
}
