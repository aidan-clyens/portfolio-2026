import { Component, signal } from '@angular/core';
import { ProjectsTab } from '../projects-tab/projects-tab';
import { ProjectsItem } from '../projects-item/projects-item';
import { PROJECT_CATEGORIES, PROJECTS, ProjectCategory, Project } from './projects.data';

@Component({
  selector: 'app-projects',
  imports: [ProjectsTab, ProjectsItem],
  templateUrl: './projects.html',
  styleUrls: ['./projects.css'],
})
export class Projects {
  // Categories
  categories: ProjectCategory[] = PROJECT_CATEGORIES.map(category => ({ ...category }));
  selectedLabel = signal<string | null>(null);

  // Projects
  projects: Project[] = PROJECTS.map(project => ({
    ...project,
    categories: [...project.categories],
  }));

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
