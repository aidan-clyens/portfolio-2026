import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-projects-tab',
  imports: [],
  templateUrl: './projects-tab.html',
  styleUrls: ['./projects-tab.css'],
})
export class ProjectsTab {
  @Input() label: string = '';
}
