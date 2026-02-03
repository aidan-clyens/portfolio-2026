import { Component } from '@angular/core';
import { ProjectsTabs } from '../projects-tabs/projects-tabs';
import { ProjectsItem } from '../projects-item/projects-item';

@Component({
  selector: 'app-projects',
  imports: [ProjectsTabs, ProjectsItem],
  templateUrl: './projects.html',
  styleUrl: './projects.css',
})
export class Projects {

}
