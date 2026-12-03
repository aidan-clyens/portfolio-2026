import { Component, inject, signal } from '@angular/core';
import { Projects } from '../projects/projects';
import { FileService } from '../file-service';

@Component({
  selector: 'app-home',
  imports: [Projects],
  templateUrl: './home.html',
  styleUrl: './home.css',
})
export class Home {

  private fileService = inject(FileService);
  
  about_me_path = signal('data/aboutme.txt');
  
  protected about_me_contents = this.fileService.readFile(this.about_me_path);
}
