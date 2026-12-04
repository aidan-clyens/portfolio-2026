import { Component, inject, signal, ChangeDetectionStrategy } from '@angular/core';
import { FileService } from '../../services/file-service'; 
import { Projects } from '../projects/projects'; 

@Component({
  selector: 'app-home',
  imports: [Projects],
  templateUrl: './home.html',
  changeDetection: ChangeDetectionStrategy.Eager,
  styleUrl: './home.css',
})
export class Home {

  private fileService = inject(FileService);

  private about_me_path = signal('data/aboutme.txt');
  
  protected about_me_contents = this.fileService.readFile(this.about_me_path);
}
