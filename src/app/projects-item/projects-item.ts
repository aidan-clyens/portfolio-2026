import { Component, input, } from '@angular/core';

@Component({
  selector: 'app-projects-item',
  imports: [],
  templateUrl: './projects-item.html',
  styleUrl: './projects-item.css',
})
export class ProjectsItem {
  label = input('');
  content = input('');
  categories = input<string[]>([]);
  visible = input(true);
}
