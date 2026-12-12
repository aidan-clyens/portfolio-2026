import { Component, inject, signal, ChangeDetectionStrategy, OnInit } from '@angular/core';
import { FileService } from '../../services/file-service'; 
import { Projects } from '../projects/projects';
import { ApiService } from '../../services/api-service';

@Component({
  selector: 'app-home',
  imports: [Projects],
  templateUrl: './home.html',
  changeDetection: ChangeDetectionStrategy.Eager,
  styleUrl: './home.css',
})
export class Home implements OnInit {

  private fileService = inject(FileService);
  private apiService = inject(ApiService);

  private about_me_path = signal('data/aboutme.txt');
  
  protected about_me_contents = this.fileService.readFile(this.about_me_path);

  ngOnInit(): void {
    this.apiService.hello();
  }
}
