import { Component, input, output } from '@angular/core';

@Component({
  selector: 'app-projects-tab',
  imports: [],
  templateUrl: './projects-tab.html',
  styleUrls: ['./projects-tab.css'],
})
export class ProjectsTab {
  label = input('');
  active = input(false);
  onClick = output<string>();

  handleClick(): void {
    this.onClick.emit(this.label());
  }
}
