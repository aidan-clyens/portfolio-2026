import { Component, input, output, ChangeDetectionStrategy } from '@angular/core';

@Component({
  selector: 'app-projects-tab',
  imports: [],
  templateUrl: './projects-tab.html',
  changeDetection: ChangeDetectionStrategy.Eager,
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
