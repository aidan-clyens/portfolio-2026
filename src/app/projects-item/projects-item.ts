import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-projects-item',
  imports: [],
  templateUrl: './projects-item.html',
  styleUrl: './projects-item.css',
})
export class ProjectsItem {
  @Input() label: string = '';
  @Input() content: string = '';
}
