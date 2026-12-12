import { inject, Injectable, signal } from "@angular/core";
import { Project, PROJECT_CATEGORIES, ProjectCategory, PROJECTS } from "../models/projects.data";
import { ApiService } from "./api-service";

@Injectable({ providedIn: 'root' })
export class ProjectService {

  private apiService = inject(ApiService);

  // Categories
  categories: ProjectCategory[] = PROJECT_CATEGORIES.map(category => ({ ...category }));
  selectedLabel = signal<string | null>(null);

  // Projects
  projects: Project[] = PROJECTS.map(project => ({
    ...project,
    categories: [...project.categories],
  }));
  
  public setCategory(category: ProjectCategory): void {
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

  public getProjects() {
    return this.apiService.getProjects();
  }

}
