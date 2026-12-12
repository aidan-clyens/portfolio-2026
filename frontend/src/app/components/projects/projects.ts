import { Component, inject, ChangeDetectionStrategy } from '@angular/core';
import { ProjectsTab } from '../projects-tab/projects-tab';
import { ProjectsItem } from '../projects-item/projects-item';
import { ProjectService } from '../../services/project-service'

@Component({
  selector: 'app-projects',
  imports: [ProjectsTab, ProjectsItem],
  templateUrl: './projects.html',
  changeDetection: ChangeDetectionStrategy.Eager,
  styleUrls: ['./projects.css'],
})
export class Projects {

  private projectService = inject(ProjectService);

  constructor() {
    const categories = this.projectService.categories;
    this.projectService.setCategory(categories[0]);
  }

  onTabClick(label: string): void {
    const categories = this.projectService.categories;
    this.projectService.setCategory(categories.find(cat => cat.label === label)!);
  }

  getCategories() {
    return this.projectService.categories;
  }

  getProjects() {
    return this.projectService.projects;
  }

}
