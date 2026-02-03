import { Component, signal } from '@angular/core';
import { ProjectsTab } from '../projects-tab/projects-tab';
import { ProjectsItem } from '../projects-item/projects-item';

export interface ProjectCategory {
  label: string;
  active: boolean;
};

export interface Project {
  label: string;
  category: string;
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
    { label: 'Software', active: false },
    { label: 'Electronics', active: false },
    { label: 'Woodworking', active: false },
  ];
  selectedLabel = signal<string | null>(null);

  // Projects
  projects: Project[] = [
    { label: 'Project A', category: 'Software', content: 'Description of Project A', visible: true },
    { label: 'Project B', category: 'Electronics', content: 'Description of Project B', visible: true },
    { label: 'Project C', category: 'Woodworking', content: 'Description of Project C', visible: true },
    { label: 'Project D', category: 'Software', content: 'Description of Project D', visible: true },
  ];

  constructor() {
    this.setCategory(this.categories[0]);
  }

  onTabClick(label: string): void {
    this.setCategory(this.categories.find(cat => cat.label === label)!);
  }

  private setCategory(category: ProjectCategory): void {
    this.selectedLabel.set(category.label);
    console.log('Selected Tab:', category.label);
    // Set selected ProjectTab component to active
    for (const item of this.categories) {
      item.active = (item.label === category.label);
    }
    
    // Filter projects based on selected category
    this.projects = this.projects.map(proj => ({
      ...proj,
      visible: proj.category === category.label
    }));
  }
}
