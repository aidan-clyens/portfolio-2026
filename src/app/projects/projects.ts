import { Component, signal } from '@angular/core';
import { ProjectsTab } from '../projects-tab/projects-tab';
import { ProjectsItem } from '../projects-item/projects-item';

export interface ProjectCategory {
  label: string;
  active: boolean;
};

export interface Project {
  label: string;
  categories: string[];
  content: string;
  visible: boolean;
};

@Component({
  selector: 'app-projects',
  imports: [ProjectsTab, ProjectsItem],
  templateUrl: './projects.html',
  styleUrls: ['./projects.css'],
})
export class Projects {
  // Categories
  categories: ProjectCategory[] = [
    { label: 'All', active: false },
    { label: 'Software', active: false },
    { label: 'Electronics', active: false },
    { label: 'Woodworking', active: false },
    { label: 'Music', active: false },
  ];
  selectedLabel = signal<string | null>(null);

  // Projects
  projects: Project[] = [
    { label: 'Project A', categories: ['Software'], content: 'Description of Project A', visible: true },
    { label: 'Project B', categories: ['Software', 'Electronics'], content: 'Description of Project B', visible: true },
    { label: 'Project C', categories: ['Woodworking'], content: 'Description of Project C', visible: true },
    { label: 'Project D', categories: ['Software', 'Music'], content: 'Description of Project D', visible: true },
  ];

  constructor() {
    this.setCategory(this.categories[0]);
  }

  onTabClick(label: string): void {
    this.setCategory(this.categories.find(cat => cat.label === label)!);
  }

  private setCategory(category: ProjectCategory): void {
    this.selectedLabel.set(category.label);
    // Set selected ProjectTab component to active
    for (const item of this.categories) {
      item.active = (item.label === category.label);
    }
    
    // Filter projects based on selected category
    this.projects = this.projects.map(proj => ({
      ...proj,
      visible: category.label === 'All' ? true : proj.categories.includes(category.label)
    }));
  }
}
